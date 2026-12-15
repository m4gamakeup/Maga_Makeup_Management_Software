"""Crea en Meta las plantillas de WhatsApp del sistema (HU12, ADR 0002).

Lee las plantillas de `backend/whatsapp/plantillas.py` (las mismas que se envían y que muestra
Configuración) y las manda a revisión con categoría UTILIDAD. Úsalo una sola vez, cuando el texto
esté aprobado por el equipo y Meta Business esté lista.

Usa la conexión registrada en Configuración (DATABASE_URL de producción y la misma llave de
cifrado) o, si falta, WHATSAPP_ACCESS_TOKEN, WHATSAPP_BUSINESS_ACCOUNT_ID y WHATSAPP_APP_ID.

    # Ver lo que se enviaría, sin llamar a Meta:
    uv run python -m backend.scripts.create_whatsapp_templates --dry-run

    # Crearlas, con un PDF de ejemplo (un estado de cuenta exportado desde la app):
    uv run python -m backend.scripts.create_whatsapp_templates --pdf estado-de-cuenta.pdf

Una plantilla que ya existe en Meta se informa y se salta. Su estado (pendiente, aprobada o
rechazada) se ve en el WhatsApp Manager.
"""

import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

from sqlalchemy.orm import Session

from backend.db import get_engine
from backend.whatsapp import credenciales
from backend.whatsapp.cliente import GRAPH_BASE_URL, TIMEOUT_SEGUNDOS
from backend.whatsapp.plantillas import PLANTILLAS, definicion_para_meta


def _peticion(url: str, token: str, datos: bytes | None, cabeceras: dict[str, str]) -> Any:
    req = urllib.request.Request(url, data=datos, method="POST", headers=cabeceras)
    req.add_header("Authorization", f"OAuth {token}" if "/upload:" in url else f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_SEGUNDOS) as resp:  # noqa: S310
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as err:
        cuerpo = err.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Meta respondió {err.code}: {cuerpo}") from err


def subir_ejemplo(pdf: Path, app_id: str, token: str, version: str) -> str:
    """Resumable Upload API: sube el PDF de ejemplo y devuelve su `header_handle`."""
    contenido = pdf.read_bytes()
    parametros = urllib.parse.urlencode(
        {"file_name": pdf.name, "file_length": len(contenido), "file_type": "application/pdf"}
    )
    sesion = _peticion(f"{GRAPH_BASE_URL}/{version}/{app_id}/uploads?{parametros}", token, b"", {})
    subida = _peticion(
        f"{GRAPH_BASE_URL}/{version}/{sesion['id']}", token, contenido, {"file_offset": "0"}
    )
    return str(subida["h"])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--pdf", type=Path, help="PDF de ejemplo para el encabezado")
    parser.add_argument("--dry-run", action="store_true", help="solo muestra el JSON")
    args = parser.parse_args()

    if args.dry_run:
        for p in PLANTILLAS:
            print(
                json.dumps(definicion_para_meta(p, "<header_handle>"), ensure_ascii=False, indent=2)
            )
        return

    with Session(get_engine()) as session:
        c = credenciales.cargar(session)
    faltan = [
        nombre
        for nombre, valor in (
            ("token de acceso", c.access_token),
            ("ID de la cuenta de WhatsApp Business", c.business_account_id),
            ("ID de la app de Meta", c.app_id),
        )
        if not valor
    ]
    if faltan:
        sys.exit(f"Falta en Configuración (o en el entorno): {', '.join(faltan)}.")
    if not args.pdf or not args.pdf.is_file():
        sys.exit("Indica con --pdf un estado de cuenta en PDF de ejemplo.")

    handle = subir_ejemplo(args.pdf, c.app_id, c.access_token, c.api_version)
    url = f"{GRAPH_BASE_URL}/{c.api_version}/{c.business_account_id}/message_templates"
    for p in PLANTILLAS:
        cuerpo = json.dumps(definicion_para_meta(p, handle)).encode("utf-8")
        try:
            r = _peticion(url, c.access_token, cuerpo, {"Content-Type": "application/json"})
            print(f"{p.nombre}: enviada a revisión (id {r.get('id')}, estado {r.get('status')}).")
        except RuntimeError as error:
            print(f"{p.nombre}: no se creó. {error}")


if __name__ == "__main__":
    main()
