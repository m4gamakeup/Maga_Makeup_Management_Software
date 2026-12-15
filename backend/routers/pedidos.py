"""Pedidos (HU01 a HU04, HU09): registrar, listar, calcular el total, verificar el inventario,
la cuota inicial (fijarla y registrar su pago) y el pago de contado."""

from typing import Annotated, Literal

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from backend.auth import current_user
from backend.db import get_session
from backend.schemas.auth import CurrentUser
from backend.schemas.pedidos import (
    CalculoPedido,
    CuotaInicialNueva,
    PagoContadoNuevo,
    PagoContadoSalida,
    PagoCuotaNuevo,
    PagoCuotaSalida,
    PedidoEnLista,
    PedidoNuevo,
    PedidoParaCalcular,
    PedidoSalida,
)
from backend.servicios import cuota_inicial, pago_contado
from backend.servicios import pedidos as servicio
from backend.servicios.autorizacion import avisos_sin_proveedor

router = APIRouter(prefix="/pedidos", tags=["pedidos"])

EstadoPedido = Literal[
    "registrado",
    "cuota_inicial_por_fijar",
    "esperando_cuota_inicial",
    "cuota_inicial_abonada",
    "autorizado",
    "listo_para_recoger",
    "despachado",
    "entregado",
    "cerrado",
]


@router.post("", response_model=PedidoSalida, status_code=status.HTTP_201_CREATED)
def registrar_pedido(
    datos: PedidoNuevo,
    session: Annotated[Session, Depends(get_session)],
    usuario: Annotated[CurrentUser, Depends(current_user)],
) -> PedidoSalida:
    """Guarda el pedido con su número (HU01 E1) y verifica sus existencias (HU02).

    Queda Registrado; si es a crédito desde $100.000 (RN01), Esperando cuota inicial cuando
    trae la cuota (HU04) o Cuota inicial por fijar cuando no (HU03). Si no pide cuota y
    requiere compra, queda Autorizado con sus compras Por recibir (HU05 E1).
    """
    pedido = servicio.crear_pedido(session, datos, usuario.document)
    return servicio.a_salida(pedido, avisos_sin_proveedor(session, [pedido]).get(pedido.id))


@router.post("/calculo", response_model=CalculoPedido, dependencies=[Depends(current_user)])
def calcular_pedido(
    datos: PedidoParaCalcular,
    session: Annotated[Session, Depends(get_session)],
) -> CalculoPedido:
    """Total, cuota inicial (HU03) y existencias (HU02) del pedido en armado. No guarda nada."""
    return servicio.calcular_pedido(session, datos)


@router.get("", response_model=list[PedidoEnLista], dependencies=[Depends(current_user)])
def listar_pedidos(
    session: Annotated[Session, Depends(get_session)],
    estado: Annotated[EstadoPedido | None, Query()] = None,
    requiere_compra: Annotated[bool | None, Query()] = None,
    cliente_id: Annotated[int | None, Query()] = None,
) -> list[PedidoEnLista]:
    """Los pedidos más recientes primero. `requiere_compra` filtra por faltantes (HU02) y
    `cliente_id` deja solo los de un cliente (sección Clientes)."""
    pedidos = servicio.listar_pedidos(
        session, estado=estado, requiere_compra=requiere_compra, cliente_id=cliente_id
    )
    avisos = avisos_sin_proveedor(session, pedidos)
    return [servicio.a_lista(p, avisos.get(p.id)) for p in pedidos]


@router.put("/{pedido_id}/cuota-inicial", response_model=PedidoSalida)
def fijar_cuota_inicial(
    pedido_id: int,
    datos: CuotaInicialNueva,
    session: Annotated[Session, Depends(get_session)],
    _: Annotated[CurrentUser, Depends(current_user)],
) -> PedidoSalida:
    """HU04 E1, E2: fija o corrige la cuota ($10.000–$100.000) antes de pagarla. El pedido
    queda Esperando cuota inicial. 409 si ya se pagó o si el pedido no la requiere."""
    return servicio.a_salida(cuota_inicial.fijar_cuota_inicial(session, pedido_id, datos))


@router.post(
    "/{pedido_id}/pago-cuota-inicial",
    response_model=PagoCuotaSalida,
    status_code=status.HTTP_201_CREATED,
)
def registrar_pago_cuota_inicial(
    pedido_id: int,
    datos: PagoCuotaNuevo,
    session: Annotated[Session, Depends(get_session)],
    usuario: Annotated[CurrentUser, Depends(current_user)],
) -> PagoCuotaSalida:
    """HU04 E3 a E5: pago único por el valor completo de la cuota. El pedido pasa a Cuota
    Inicial Abonada y nace su deuda por el saldo (HU10)."""
    return cuota_inicial.registrar_pago_cuota(session, pedido_id, datos, usuario.document)


@router.post(
    "/{pedido_id}/pago-contado",
    response_model=PagoContadoSalida,
    status_code=status.HTTP_201_CREATED,
)
def registrar_pago_contado(
    pedido_id: int,
    datos: PagoContadoNuevo,
    session: Annotated[Session, Depends(get_session)],
    usuario: Annotated[CurrentUser, Depends(current_user)],
) -> PagoContadoSalida:
    """HU09 E2, E3: pago único por el valor exacto (total + envío del cliente). El pedido pasa
    a Pagado. 409 si ya se pagó o si es a crédito."""
    return pago_contado.registrar_pago_contado(session, pedido_id, datos, usuario.document)
