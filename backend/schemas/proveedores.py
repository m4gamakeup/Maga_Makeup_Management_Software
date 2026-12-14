"""Esquemas de proveedores (HU06): registrar, editar, listar y ver el detalle."""

from typing import Any

from pydantic import BaseModel, Field, field_validator

from backend.reglas.proveedor import (
    error_en_productos_ofrecidos,
    normalizar_telefono_proveedor,
    telefono_proveedor_valido,
)
from backend.schemas.productos import _precio_compra
from backend.schemas.validacion import error, texto_obligatorio

NOMBRE_OBLIGATORIO = "Escribe el nombre del proveedor."
TELEFONO_OBLIGATORIO = "Escribe el teléfono del proveedor."
TELEFONO_INVALIDO = (
    "Escribe un celular de 10 dígitos que empiece por 3 o un fijo de Medellín (604 y 7 dígitos)."
)
PRODUCTO_OBLIGATORIO = "Elige el producto."


class ProductoOfrecido(BaseModel):
    """Un producto que ofrece el proveedor y a qué precio se lo compra la empresa."""

    producto_id: int = Field(None, validate_default=True)
    precio_compra: int = Field(None, validate_default=True)

    @field_validator("producto_id", mode="before")
    @classmethod
    def check_producto_id(cls, valor: Any) -> int:
        if valor is None or valor == "" or isinstance(valor, bool):
            raise error("producto_id", PRODUCTO_OBLIGATORIO)
        return valor

    @field_validator("precio_compra", mode="before")
    @classmethod
    def check_precio_compra(cls, valor: Any) -> int:
        return _precio_compra(valor)


class ProveedorNuevo(BaseModel):
    """Registrar (E1, E2, E3) o editar un proveedor. Los productos son opcionales."""

    nombre: str = Field(None, validate_default=True)
    telefono: str = Field(None, validate_default=True)
    productos: list[ProductoOfrecido] = Field(default_factory=list)

    @field_validator("nombre", mode="before")
    @classmethod
    def check_nombre(cls, valor: Any) -> str:
        return texto_obligatorio(valor, "nombre", NOMBRE_OBLIGATORIO)

    @field_validator("telefono", mode="before")
    @classmethod
    def check_telefono(cls, valor: Any) -> str:
        telefono = normalizar_telefono_proveedor(
            texto_obligatorio(valor, "telefono", TELEFONO_OBLIGATORIO)
        )
        if not telefono_proveedor_valido(telefono):
            raise error("telefono", TELEFONO_INVALIDO)
        return telefono

    @field_validator("productos")
    @classmethod
    def check_productos(cls, valor: list[ProductoOfrecido]) -> list[ProductoOfrecido]:
        problema = error_en_productos_ofrecidos([p.producto_id for p in valor])
        if problema:
            raise error("productos", problema)
        return valor


class ProductoOfrecidoSalida(BaseModel):
    producto_id: int
    nombre: str
    marca: str
    peso: str | None
    precio_compra: int
    activo: bool


class ProveedorEnLista(BaseModel):
    id: int
    nombre: str
    telefono: str
    # Cuántos productos ofrece (filas de `producto_proveedores`).
    productos: int


class ProveedorDetalle(BaseModel):
    id: int
    nombre: str
    telefono: str
    productos: list[ProductoOfrecidoSalida]
