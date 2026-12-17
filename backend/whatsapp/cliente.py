"""Cliente HTTP de la WhatsApp Cloud API de Meta (ADR 0002). Es el único que llama a Meta.

Sin token o sin número (local, CI, o mientras Meta no esté lista), o con WHATSAPP_TEST_MODE, no
llama a Meta: devuelve un envío simulado para que el resto del sistema funcione igual. Las pruebas
reemplazan `get_whatsapp_client` por un doble.
"""

import copy
import json
import urllib.error
import urllib.request
import uuid
from dataclasses import dataclass
from typing import Annotated, Any, Protocol

from fastapi import Depends
from sqlalchemy.orm import Session

from backend.db import get_session
from backend.whatsapp import credenciales

GRAPH_BASE_URL = "https://graph.facebook.com"
TIMEOUT_SEGUNDOS = 20


class ErrorWhatsApp(Exception):
    """Meta rechazó la petición o no se pudo llegar a ella. El mensaje va en español."""


@dataclass(frozen=True)
class ResultadoEnvio:
    message_id: str
    simulado: bool = False


def _detalle_error(cuerpo: str) -> str:
    """El mensaje de error de Meta, si viene en el JSON."""
    try:
        error = json.loads(cuerpo).get("error") or {}
    except ValueError:
        return cuerpo[:200]
    detalle = (error.get("error_data") or {}).get("details") or error.get("message") or ""
    return str(detalle)[:300]


class ProveedorWhatsApp(Protocol):
    """Lo que el resto del sistema usa de un proveedor de WhatsApp: la Cloud API de Meta
    (`ClienteWhatsApp`) o UltraMsg (`backend/whatsapp/ultramsg.py`)."""

    proveedor: str

    @property
    def configurado(self) -> bool: ...

    @property
    def modo_prueba(self) -> bool: ...

    def enviar_documento(
        self, telefono_e164: str, pdf: bytes, nombre_archivo: str, plantilla: dict[str, Any]
    ) -> ResultadoEnvio: ...

    def probar_conexion(self) -> str: ...


class ClienteWhatsApp:
    proveedor = "cloud_api"

    def __init__(
        self,
        access_token: str,
        phone_number_id: str,
        api_version: str = "v26.0",
        modo_prueba: bool = False,
    ) -> None:
        self.access_token = access_token.strip()
        self.phone_number_id = phone_number_id.strip()
        self.api_version = (api_version or "v26.0").strip()
        self._modo_prueba = modo_prueba

    @property
    def configurado(self) -> bool:
        return bool(self.access_token and self.phone_number_id)

    @property
    def modo_prueba(self) -> bool:
        """True si los envíos se simulan: falta configurar Meta o se pidió modo de prueba."""
        return self._modo_prueba or not self.configurado

    def _url(self, ruta: str) -> str:
        return f"{GRAPH_BASE_URL}/{self.api_version}/{ruta}"

    def _peticion(self, req: urllib.request.Request) -> dict[str, Any]:
        req.add_header("Authorization", f"Bearer {self.access_token}")
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT_SEGUNDOS) as resp:  # noqa: S310
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as err:
            detalle = _detalle_error(err.read().decode("utf-8", errors="replace"))
            raise ErrorWhatsApp(f"Meta rechazó la petición ({err.code}): {detalle}") from err
        except OSError as err:
            raise ErrorWhatsApp("No se pudo conectar con Meta. Inténtalo de nuevo.") from err

    def _subir_pdf(self, pdf: bytes, nombre_archivo: str) -> str:
        limite = f"----MagaMakeUp{uuid.uuid4().hex}"
        cuerpo = (
            (
                f"--{limite}\r\n"
                'Content-Disposition: form-data; name="messaging_product"\r\n\r\n'
                "whatsapp\r\n"
                f"--{limite}\r\n"
                'Content-Disposition: form-data; name="type"\r\n\r\n'
                "application/pdf\r\n"
                f"--{limite}\r\n"
                f'Content-Disposition: form-data; name="file"; filename="{nombre_archivo}"\r\n'
                "Content-Type: application/pdf\r\n\r\n"
            ).encode()
            + pdf
            + f"\r\n--{limite}--\r\n".encode()
        )
        req = urllib.request.Request(
            self._url(f"{self.phone_number_id}/media"),
            data=cuerpo,
            method="POST",
            headers={"Content-Type": f"multipart/form-data; boundary={limite}"},
        )
        media_id = self._peticion(req).get("id")
        if not media_id:
            raise ErrorWhatsApp("Meta no devolvió el identificador del PDF subido.")
        return str(media_id)

    def enviar_documento(
        self, telefono_e164: str, pdf: bytes, nombre_archivo: str, plantilla: dict[str, Any]
    ) -> ResultadoEnvio:
        """Sube el PDF y envía la plantilla con el PDF en el encabezado."""
        if self.modo_prueba:
            return ResultadoEnvio(message_id=f"prueba-{uuid.uuid4().hex}", simulado=True)

        media_id = self._subir_pdf(pdf, nombre_archivo)
        con_pdf = copy.deepcopy(plantilla)
        for componente in con_pdf.get("components", []):
            if componente.get("type") == "header":
                for parametro in componente.get("parameters", []):
                    if parametro.get("type") == "document":
                        parametro["document"]["id"] = media_id
        payload = {
            "messaging_product": "whatsapp",
            "recipient_type": "individual",
            "to": telefono_e164,
            "type": "template",
            "template": con_pdf,
        }
        req = urllib.request.Request(
            self._url(f"{self.phone_number_id}/messages"),
            data=json.dumps(payload).encode("utf-8"),
            method="POST",
            headers={"Content-Type": "application/json"},
        )
        mensajes = self._peticion(req).get("messages") or []
        message_id = mensajes[0].get("id") if mensajes else None
        if not message_id:
            raise ErrorWhatsApp("Meta no devolvió el identificador del mensaje.")
        return ResultadoEnvio(message_id=str(message_id))

    def probar_conexion(self) -> str:
        """Consulta el número que envía. Devuelve su nombre visible o lanza ErrorWhatsApp."""
        if not self.configurado:
            raise ErrorWhatsApp(
                "Falta configurar WHATSAPP_ACCESS_TOKEN y WHATSAPP_PHONE_NUMBER_ID en Vercel."
            )
        req = urllib.request.Request(
            self._url(f"{self.phone_number_id}?fields=display_phone_number,verified_name"),
            method="GET",
        )
        datos = self._peticion(req)
        return str(datos.get("display_phone_number") or datos.get("verified_name") or "")


def get_whatsapp_client(
    session: Annotated[Session, Depends(get_session)],
) -> ProveedorWhatsApp:
    """El proveedor elegido (Cloud API o UltraMsg) con lo que registró el Administrador en
    Configuración o, si falta, con el entorno."""
    c = credenciales.cargar(session)
    if c.proveedor == credenciales.ULTRAMSG:
        from backend.whatsapp.ultramsg import ClienteUltraMsg  # evita el import circular

        return ClienteUltraMsg(
            instance_id=c.ultramsg_instance_id, token=c.ultramsg_token, modo_prueba=c.modo_prueba
        )
    return ClienteWhatsApp(
        access_token=c.access_token,
        phone_number_id=c.phone_number_id,
        api_version=c.api_version,
        modo_prueba=c.modo_prueba,
    )
