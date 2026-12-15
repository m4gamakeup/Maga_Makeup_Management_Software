"""Detalle del pedido, despacho y entrega (HU08).

Consultar es para los tres roles; despachar y registrar la entrega, para la Dueña (y el
Administrador, que puede todo).
"""

from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.auth import current_user, require_role
from backend.db import get_session
from backend.schemas.auth import CurrentUser
from backend.schemas.despacho import EntregaNueva, VerificacionDespacho
from backend.schemas.pedidos import PedidoSalida
from backend.servicios import despacho as servicio
from backend.servicios.pedidos import a_salida

solo_duena = require_role("duena")
router = APIRouter(prefix="/pedidos", tags=["despacho"])


@router.get("/{pedido_id}", response_model=PedidoSalida, dependencies=[Depends(current_user)])
def detalle_pedido(
    pedido_id: int, session: Annotated[Session, Depends(get_session)]
) -> PedidoSalida:
    """El pedido con sus productos, entrega y repartidor. 404 si no existe."""
    return a_salida(servicio.obtener(session, pedido_id))


@router.get(
    "/{pedido_id}/despacho",
    response_model=VerificacionDespacho,
    dependencies=[Depends(current_user)],
)
def verificar_despacho(
    pedido_id: int, session: Annotated[Session, Depends(get_session)]
) -> VerificacionDespacho:
    """La revisión antes de despachar: pago (E3), existencias de hoy (E4) y condiciones (E5)."""
    return servicio.verificar(servicio.obtener(session, pedido_id))


@router.put("/{pedido_id}/entrega", response_model=PedidoSalida, dependencies=[Depends(solo_duena)])
def guardar_entrega(
    pedido_id: int, datos: EntregaNueva, session: Annotated[Session, Depends(get_session)]
) -> PedidoSalida:
    """Guarda modalidad, fecha y hora, dirección, costo de envío y repartidor (E1, E2, E5).
    409 si el pedido ya salió."""
    return a_salida(servicio.guardar_entrega(session, pedido_id, datos))


@router.post("/{pedido_id}/despachar", response_model=PedidoSalida)
def despachar(
    pedido_id: int,
    session: Annotated[Session, Depends(get_session)],
    usuario: Annotated[CurrentUser, Depends(solo_duena)],
) -> PedidoSalida:
    """Despachado (domicilio) o Listo para recoger (bodega). 409 con el motivo si falta el pago
    (E3), existencias (E4) o condiciones (E5). Descuenta el inventario."""
    return a_salida(servicio.despachar(session, pedido_id, usuario.document))


@router.post(
    "/{pedido_id}/entregar", response_model=PedidoSalida, dependencies=[Depends(solo_duena)]
)
def entregar(pedido_id: int, session: Annotated[Session, Depends(get_session)]) -> PedidoSalida:
    """Registra la entrega o la recogida; en crédito < $100.000 nace la deuda (HU10)."""
    return a_salida(servicio.entregar(session, pedido_id))
