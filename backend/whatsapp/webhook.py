"""Webhook de la WhatsApp Cloud API (ADR 0002): verificación y estados de entrega (HU12 E3).

GET responde el reto de Meta con el token de verificación. POST solo se procesa si la firma
X-Hub-Signature-256 coincide con el secreto de la app; sin secreto configurado se rechaza todo.
Ambos salen de Configuración o, si faltan, de WHATSAPP_VERIFY_TOKEN y WHATSAPP_APP_SECRET.
"""

import hashlib
import hmac
import json
from typing import Annotated, Any

from fastapi import APIRouter, Depends, Header, HTTPException, Query, Request, Response, status
from sqlalchemy.orm import Session

from backend.db import get_session
from backend.servicios.envios import registrar_estado_entrega
from backend.whatsapp import credenciales

router = APIRouter(prefix="/whatsapp", tags=["whatsapp"])


@router.get("/webhook")
def verificar(
    session: Annotated[Session, Depends(get_session)],
    hub_mode: Annotated[str | None, Query(alias="hub.mode")] = None,
    hub_verify_token: Annotated[str | None, Query(alias="hub.verify_token")] = None,
    hub_challenge: Annotated[str | None, Query(alias="hub.challenge")] = None,
) -> Response:
    token = credenciales.cargar(session).verify_token
    if (
        hub_mode == "subscribe"
        and token
        and hub_verify_token
        and hmac.compare_digest(hub_verify_token, token)
    ):
        return Response(content=hub_challenge or "", media_type="text/plain")
    raise HTTPException(status.HTTP_403_FORBIDDEN, "Token de verificación inválido.")


def firma_valida(cuerpo: bytes, firma: str | None, secreto: str) -> bool:
    if not secreto or not firma or not firma.startswith("sha256="):
        return False
    esperada = hmac.new(secreto.encode(), cuerpo, hashlib.sha256).hexdigest()
    return hmac.compare_digest(esperada, firma.removeprefix("sha256="))


def _error(estado: dict[str, Any]) -> str | None:
    errores = estado.get("errors") or []
    if not errores:
        return None
    primero = errores[0]
    detalle = (primero.get("error_data") or {}).get("details") or primero.get("title") or ""
    return f"Meta: {detalle} ({primero.get('code', '')})"[:300]


@router.post("/webhook")
async def recibir(
    request: Request,
    session: Annotated[Session, Depends(get_session)],
    x_hub_signature_256: Annotated[str | None, Header()] = None,
) -> dict[str, str]:
    cuerpo = await request.body()
    if not firma_valida(cuerpo, x_hub_signature_256, credenciales.cargar(session).app_secret):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Firma inválida.")
    try:
        datos: dict[str, Any] = json.loads(cuerpo)
    except ValueError:
        return {"status": "ignored"}

    cambio = False
    for entrada in datos.get("entry") or []:
        for change in entrada.get("changes") or []:
            for estado in (change.get("value") or {}).get("statuses") or []:
                message_id, valor = estado.get("id"), estado.get("status")
                if message_id and valor:
                    cambio |= registrar_estado_entrega(session, message_id, valor, _error(estado))
    if cambio:
        session.commit()
    return {"status": "ok"}
