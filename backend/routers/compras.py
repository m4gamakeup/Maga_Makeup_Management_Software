"""Compras al proveedor y llegada de productos a la bodega (HU07)."""

from typing import Annotated

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from backend.auth import current_user, logged_in_user
from backend.db import get_session
from backend.modelos import User
from backend.schemas.compras import CompraNueva, CompraSalida, EstadoCompra, LlegadaNueva
from backend.servicios import compras as servicio

router = APIRouter(tags=["compras"], dependencies=[Depends(current_user)])


@router.get("/compras", response_model=list[CompraSalida])
def listar_compras(
    session: Annotated[Session, Depends(get_session)],
    estado: Annotated[EstadoCompra | None, Query()] = None,
) -> list[CompraSalida]:
    """Las compras más recientes primero (hasta 200). `estado` filtra: por recibir, recibidas o
    recibidas con novedades."""
    return servicio.listar_compras(session, estado)


@router.post("/compras", response_model=CompraSalida, status_code=status.HTTP_201_CREATED)
def registrar_compra(
    datos: CompraNueva,
    session: Annotated[Session, Depends(get_session)],
    usuario: Annotated[User, Depends(logged_in_user)],
) -> CompraSalida:
    """Registra la compra al proveedor; queda por recibir (E5: cantidades y precios mayores a 0)."""
    return servicio.salida(session, servicio.registrar_compra(session, datos, usuario.id))


@router.get("/compras/{compra_id}", response_model=CompraSalida)
def ver_compra(compra_id: int, session: Annotated[Session, Depends(get_session)]) -> CompraSalida:
    return servicio.salida(session, servicio.obtener_compra(session, compra_id))


@router.post("/compras/{compra_id}/llegada", response_model=CompraSalida)
def registrar_llegada(
    compra_id: int,
    datos: LlegadaNueva,
    session: Annotated[Session, Depends(get_session)],
    usuario: Annotated[User, Depends(logged_in_user)],
) -> CompraSalida:
    """Registra lo que llegó de cada producto y cuántas unidades pasan la revisión de calidad.
    Solo las aprobadas suben al inventario (E1–E4). 409 si la compra ya se recibió."""
    compra = servicio.registrar_llegada(session, compra_id, datos, usuario.id)
    return servicio.salida(session, compra)
