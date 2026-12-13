"""Compras al proveedor y llegada de productos a la bodega (HU07). Dinero en pesos enteros.

Los errores 422 llegan con la ruta del campo: el de un producto, como `lineas.2.cantidad_recibida`.
"""

from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field, field_validator

from backend.schemas.productos import ProveedorSalida, _precio_compra
from backend.schemas.validacion import entero_obligatorio, error, texto_opcional

EstadoCompra = Literal["por_recibir", "recibida", "recibida_con_novedades"]

MENSAJES = {
    "proveedor_id": "Elige el proveedor.",
    "producto_id": "Elige el producto.",
    "lineas_compra": "Agrega al menos un producto a la compra.",
    "lineas_llegada": "Registra cuántas unidades llegaron de cada producto.",
    "entero": "La cantidad debe ser un número entero.",
    "cantidad_comprada": "La cantidad comprada debe ser mayor a 0.",
    "negativa": "La cantidad no puede ser negativa.",
}


def _id(valor: Any, campo: str) -> int:
    """Un id es un entero positivo; cualquier otra cosa pide elegir el registro."""
    identificador = entero_obligatorio(valor, campo, MENSAJES[campo], MENSAJES[campo])
    if identificador <= 0:
        raise error(campo, MENSAJES[campo])
    return identificador


def _cantidad_no_negativa(valor: Any, campo: str, mensaje_falta: str) -> int:
    cantidad = entero_obligatorio(valor, campo, mensaje_falta, MENSAJES["entero"])
    if cantidad < 0:
        raise error(campo, MENSAJES["negativa"])
    return cantidad


def _lista(valor: Any, mensaje: str) -> Any:
    if not valor or not isinstance(valor, list):
        raise error("lineas", mensaje)
    return valor


# --- Registrar la compra -------------------------------------------------------------------


class LineaCompraNueva(BaseModel):
    """Un producto de la compra: cuántas unidades y a qué precio (E5: ni 0, ni negativos, ni
    texto)."""

    producto_id: int = Field(None, validate_default=True)
    cantidad_comprada: int = Field(None, validate_default=True)
    precio_compra: int = Field(None, validate_default=True)

    @field_validator("producto_id", mode="before")
    @classmethod
    def check_producto(cls, valor: Any) -> int:
        return _id(valor, "producto_id")

    @field_validator("cantidad_comprada", mode="before")
    @classmethod
    def check_cantidad(cls, valor: Any) -> int:
        cantidad = entero_obligatorio(
            valor,
            "cantidad_comprada",
            "Escribe cuántas unidades compraste.",
            MENSAJES["entero"],
        )
        if cantidad <= 0:
            raise error("cantidad_comprada", MENSAJES["cantidad_comprada"])
        return cantidad

    @field_validator("precio_compra", mode="before")
    @classmethod
    def check_precio(cls, valor: Any) -> int:
        return _precio_compra(valor)


class CompraNueva(BaseModel):
    """Compra al proveedor que queda por recibir. El total lo calcula el backend."""

    proveedor_id: int = Field(None, validate_default=True)
    lineas: list[LineaCompraNueva] = Field(None, validate_default=True)

    @field_validator("proveedor_id", mode="before")
    @classmethod
    def check_proveedor(cls, valor: Any) -> int:
        return _id(valor, "proveedor_id")

    @field_validator("lineas", mode="before")
    @classmethod
    def check_lineas(cls, valor: Any) -> Any:
        return _lista(valor, MENSAJES["lineas_compra"])


# --- Registrar la llegada ------------------------------------------------------------------


class LineaLlegadaNueva(BaseModel):
    """Lo que llegó de un producto: unidades recibidas y cuántas pasan la revisión de calidad.

    Una línea puede llegar en 0 (todas faltaron); que lleguen más de las compradas o que se
    aprueben más de las que llegaron lo revisan las reglas con los datos de la compra.
    """

    producto_id: int = Field(None, validate_default=True)
    cantidad_recibida: int = Field(None, validate_default=True)
    cantidad_aprobada: int = Field(None, validate_default=True)
    observaciones: str | None = None

    @field_validator("producto_id", mode="before")
    @classmethod
    def check_producto(cls, valor: Any) -> int:
        return _id(valor, "producto_id")

    @field_validator("cantidad_recibida", mode="before")
    @classmethod
    def check_recibida(cls, valor: Any) -> int:
        return _cantidad_no_negativa(
            valor, "cantidad_recibida", "Escribe cuántas unidades llegaron."
        )

    @field_validator("cantidad_aprobada", mode="before")
    @classmethod
    def check_aprobada(cls, valor: Any) -> int:
        return _cantidad_no_negativa(
            valor, "cantidad_aprobada", "Escribe cuántas unidades pasan la revisión de calidad."
        )

    @field_validator("observaciones", mode="before")
    @classmethod
    def check_observaciones(cls, valor: Any) -> str | None:
        return texto_opcional(valor)


class LlegadaNueva(BaseModel):
    """La llegada de una compra: una línea por cada producto de la compra."""

    lineas: list[LineaLlegadaNueva] = Field(None, validate_default=True)

    @field_validator("lineas", mode="before")
    @classmethod
    def check_lineas(cls, valor: Any) -> Any:
        return _lista(valor, MENSAJES["lineas_llegada"])


# --- Salida --------------------------------------------------------------------------------


class LineaCompraSalida(BaseModel):
    producto_id: int
    nombre: str
    marca: str
    peso: str | None
    imagen_url: str
    cantidad_comprada: int
    precio_compra: int
    subtotal: int
    # Null mientras la compra está por recibir.
    cantidad_recibida: int | None
    cantidad_aprobada: int | None
    cantidad_rechazada: int | None
    cantidad_faltante: int | None
    observaciones: str | None


class CompraSalida(BaseModel):
    id: int
    proveedor: ProveedorSalida
    pedido_id: int | None
    estado: EstadoCompra
    creada_en: datetime
    registrada_por: str | None
    recibida_en: datetime | None
    recibida_por: str | None
    total: int
    unidades_compradas: int
    # Null mientras la compra está por recibir.
    unidades_aprobadas: int | None
    unidades_rechazadas: int | None
    unidades_faltantes: int | None
    lineas: list[LineaCompraSalida]
