"""Cliente HTTP de UltraMsg (ultramsg.com), proveedor alterno a la Cloud API de Meta.

Decisión de Sergio (16 dic 2026): mientras la cuenta de Meta no esté lista, el estado de cuenta
puede salir por UltraMsg. UltraMsg no usa plantillas aprobadas: envía el PDF con el texto como
pie de foto (`caption`), el mismo texto de la plantilla con sus variables reemplazadas
(`plantillas.texto_libre`). Es, con `cliente.py`, el único módulo que llama a un proveedor.

Sin instancia o sin token, o con modo de prueba, no llama a UltraMsg: devuelve un envío simulado.
"""

import base64
import json
import urllib.error
import urllib.parse
import urllib.request
import uuid
from typing import Any

from backend.whatsapp import plantillas
from backend.whatsapp.cliente import ErrorWhatsApp, ResultadoEnvio

BASE_URL = "https://api.ultramsg.com"
TIMEOUT_SEGUNDOS = 30
LIMITE_CAPTION = 1024  # UltraMsg corta el pie del documento en 1024 caracteres
ESTADO_CONECTADO = "authenticated"
# Cloudflare, delante de api.ultramsg.com, rechaza con 403 "error code: 1010" el agente por
# defecto de urllib ("Python-urllib/3.x"). Se envía uno propio, como cualquier cliente HTTP.
USER_AGENT = "Mozilla/5.0 (compatible; MagaMakeUp/1.0; +https://maga-makeup.vercel.app)"


def normalizar_instancia(instancia: str) -> str:
    """'12345' o 'instance12345' → 'instance12345' (UltraMsg muestra las dos formas)."""
    texto = (instancia or "").strip()
    return f"instance{texto}" if texto.isdigit() else texto


def _detalle_error(datos: Any) -> str:
    """El error de UltraMsg en texto: viene como cadena o como lista de {campo: mensaje}."""
    error = datos.get("error") if isinstance(datos, dict) else None
    if isinstance(error, list):
        partes = []
        for item in error:
            if isinstance(item, dict):
                partes.extend(f"{k}: {v}" for k, v in item.items())
            else:
                partes.append(str(item))
        return "; ".join(partes)[:300]
    return str(error or datos)[:300]


class ClienteUltraMsg:
    proveedor = "ultramsg"

    def __init__(self, instance_id: str, token: str, modo_prueba: bool = False) -> None:
        self.instance_id = normalizar_instancia(instance_id)
        self.token = (token or "").strip()
        self._modo_prueba = modo_prueba

    @property
    def configurado(self) -> bool:
        return bool(self.instance_id and self.token)

    @property
    def modo_prueba(self) -> bool:
        """True si los envíos se simulan: falta la instancia o el token, o se pidió modo prueba."""
        return self._modo_prueba or not self.configurado

    def _url(self, ruta: str) -> str:
        return f"{BASE_URL}/{urllib.parse.quote(self.instance_id)}/{ruta}"

    def _peticion(self, req: urllib.request.Request) -> dict[str, Any]:
        req.add_header("User-Agent", USER_AGENT)
        req.add_header("Accept", "application/json")
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT_SEGUNDOS) as resp:  # noqa: S310
                cuerpo = resp.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as err:
            cuerpo = err.read().decode("utf-8", errors="replace")
            try:
                detalle = _detalle_error(json.loads(cuerpo))
            except ValueError:
                detalle = cuerpo[:200]
            raise ErrorWhatsApp(f"UltraMsg rechazó la petición ({err.code}): {detalle}") from err
        except OSError as err:
            raise ErrorWhatsApp("No se pudo conectar con UltraMsg. Inténtalo de nuevo.") from err
        try:
            datos = json.loads(cuerpo)
        except ValueError as err:
            raise ErrorWhatsApp("UltraMsg devolvió una respuesta que no se pudo leer.") from err
        # UltraMsg responde 200 aun con errores (token equivocado, número inválido…).
        if isinstance(datos, dict) and datos.get("error"):
            raise ErrorWhatsApp(f"UltraMsg rechazó la petición: {_detalle_error(datos)}")
        return datos if isinstance(datos, dict) else {"respuesta": datos}

    def enviar_documento(
        self, telefono_e164: str, pdf: bytes, nombre_archivo: str, plantilla: dict[str, Any]
    ) -> ResultadoEnvio:
        """Envía el PDF con el texto del mensaje como pie. `plantilla` es el mismo objeto que
        recibe la Cloud API; de él sale el texto (sin plantillas aprobadas)."""
        if self.modo_prueba:
            return ResultadoEnvio(message_id=f"prueba-{uuid.uuid4().hex}", simulado=True)

        texto = plantillas.texto_libre(plantilla)[:LIMITE_CAPTION]
        datos = urllib.parse.urlencode(
            {
                "token": self.token,
                "to": f"+{telefono_e164.lstrip('+')}",
                "filename": nombre_archivo,
                "document": base64.b64encode(pdf).decode("ascii"),
                "caption": texto,
            }
        ).encode("utf-8")
        req = urllib.request.Request(
            self._url("messages/document"),
            data=datos,
            method="POST",
            headers={"Content-Type": "application/x-www-form-urlencoded"},
        )
        respuesta = self._peticion(req)
        enviado = str(respuesta.get("sent", "")).lower() == "true"
        message_id = respuesta.get("id")
        if not enviado or not message_id:
            raise ErrorWhatsApp(
                f"UltraMsg no confirmó el envío: {_detalle_error(respuesta) or 'sin detalle'}"
            )
        return ResultadoEnvio(message_id=f"ultramsg-{message_id}")

    def probar_conexion(self) -> str:
        """Consulta el estado de la instancia. Devuelve el número conectado (o '') o lanza
        ErrorWhatsApp si la instancia no está vinculada a un WhatsApp."""
        if not self.configurado:
            raise ErrorWhatsApp("Falta el ID de la instancia o el token de UltraMsg.")
        consulta = urllib.parse.urlencode({"token": self.token})
        estado = self._peticion(
            urllib.request.Request(self._url(f"instance/status?{consulta}"), method="GET")
        )
        cuenta = (estado.get("status") or {}).get("accountStatus") or {}
        if cuenta.get("status") != ESTADO_CONECTADO:
            raise ErrorWhatsApp(
                "La instancia de UltraMsg no está vinculada a WhatsApp "
                f"(estado: {cuenta.get('status') or 'desconocido'}). Escanea el código QR en "
                "ultramsg.com e inténtalo de nuevo."
            )
        try:
            yo = self._peticion(
                urllib.request.Request(self._url(f"instance/me?{consulta}"), method="GET")
            )
        except ErrorWhatsApp:
            return ""
        numero = str(yo.get("id") or "").split("@")[0]
        return f"+{numero}" if numero.isdigit() else ""
