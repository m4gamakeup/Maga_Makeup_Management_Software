"""Proveedores (HU06): registrar, editar, listar y ver el detalle. Los tres roles tienen acceso
(docs/arquitectura.md, Permisos). La lista corta para los selectores (`GET /api/proveedores`)
sigue en routers/productos.py."""

from typing import Annotated

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from backend.auth import current_user
from backend.db import get_session
from backend.schemas.proveedores import ProveedorDetalle, ProveedorEnLista, ProveedorNuevo
from backend.servicios import proveedores as servicio

router = APIRouter(
    prefix="/proveedores", tags=["proveedores"], dependencies=[Depends(current_user)]
)


@router.post("", response_model=ProveedorDetalle, status_code=status.HTTP_201_CREATED)
def registrar_proveedor(
    datos: ProveedorNuevo, session: Annotated[Session, Depends(get_session)]
) -> ProveedorDetalle:
    """Registra un proveedor con los productos que ofrece (E1). 409 si el teléfono ya es de otro
    proveedor (E2); 422 en el campo que falta o está mal (E3)."""
    return servicio.detalle(session, servicio.crear_proveedor(session, datos))


@router.get("/lista", response_model=list[ProveedorEnLista])
def listar_proveedores(
    session: Annotated[Session, Depends(get_session)],
) -> list[ProveedorEnLista]:
    """Todos los proveedores por nombre, con teléfono y cuántos productos ofrecen."""
    return servicio.listar(session)


@router.get("/{proveedor_id}", response_model=ProveedorDetalle)
def ver_proveedor(
    proveedor_id: int, session: Annotated[Session, Depends(get_session)]
) -> ProveedorDetalle:
    """El proveedor con los productos que ofrece y su precio. 404 si no existe."""
    return servicio.detalle(session, servicio.obtener(session, proveedor_id))


@router.put("/{proveedor_id}", response_model=ProveedorDetalle)
def editar_proveedor(
    proveedor_id: int, datos: ProveedorNuevo, session: Annotated[Session, Depends(get_session)]
) -> ProveedorDetalle:
    """Corrige nombre, teléfono y productos con las validaciones del registro. 409 si el teléfono
    es de otro proveedor, 404 si no existe."""
    return servicio.detalle(session, servicio.editar_proveedor(session, proveedor_id, datos))
