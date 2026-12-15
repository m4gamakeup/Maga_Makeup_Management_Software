"""Despacho y entrega del pedido (HU08)."""

from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field, ValidationInfo, field_validator

from backend.reglas.cliente import normalizar_telefono, telefono_valido
from backend.reglas.despacho import (
    DOMICILIO,
    FALTA_COSTO_ENVIO,
    FALTA_DIRECCION,
    FALTA_FECHA,
    FALTA_MODALIDAD,
)
from backend.schemas.validacion import entero_obligatorio, error, texto_opcional

REPARTIDOR_TELEFONO_INVALIDO = (
    "El teléfono del repartidor debe ser un celular de 10 dígitos que empiece por 3."
)
REPARTIDOR_SIN_NOMBRE = "Escribe el nombre del repartidor."
COSTO_ENVIO_INVALIDO = "El costo del envío debe ser $0 o más."


class EntregaNueva(BaseModel):
    """Condiciones de entrega y repartidor (E1, E2, E5). Se guardan antes de despachar."""

    modalidad_entrega: Literal["domicilio", "bodega"] = Field(None, validate_default=True)
    fecha_entrega_acordada: datetime = Field(None, validate_default=True)
    direccion_entrega: str | None = Field(None, validate_default=True)
    costo_envio: int | None = Field(None, validate_default=True)
    # El teléfono va antes para que el nombre sepa si hace falta (un teléfono sin nombre).
    repartidor_telefono: str | None = Field(None, validate_default=True)
    repartidor_nombre: str | None = Field(None, validate_default=True)

    @field_validator("modalidad_entrega", mode="before")
    @classmethod
    def check_modalidad(cls, valor: Any) -> str:
        if valor not in ("domicilio", "bodega"):
            raise error("modalidad_entrega", FALTA_MODALIDAD)
        return valor

    @field_validator("fecha_entrega_acordada", mode="before")
    @classmethod
    def check_fecha(cls, valor: Any) -> Any:
        if valor in (None, ""):
            raise error("fecha_entrega_acordada", FALTA_FECHA)
        return valor

    @field_validator("direccion_entrega", mode="before")
    @classmethod
    def check_direccion(cls, valor: Any, info: ValidationInfo) -> str | None:
        direccion = texto_opcional(valor)
        if info.data.get("modalidad_entrega") == DOMICILIO and not direccion:
            raise error("direccion_entrega", FALTA_DIRECCION)
        return direccion if info.data.get("modalidad_entrega") == DOMICILIO else None

    @field_validator("costo_envio", mode="before")
    @classmethod
    def check_costo(cls, valor: Any, info: ValidationInfo) -> int | None:
        if info.data.get("modalidad_entrega") != DOMICILIO:
            return 0  # E2: recoger en bodega no tiene envío
        costo = entero_obligatorio(valor, "costo_envio", FALTA_COSTO_ENVIO, COSTO_ENVIO_INVALIDO)
        if costo < 0:
            raise error("costo_envio", COSTO_ENVIO_INVALIDO)
        return costo

    @field_validator("repartidor_telefono", mode="before")
    @classmethod
    def check_repartidor_telefono(cls, valor: Any) -> str | None:
        telefono = texto_opcional(valor)
        if telefono is None:
            return None
        telefono = normalizar_telefono(telefono)
        if not telefono_valido(telefono):
            raise error("repartidor_telefono", REPARTIDOR_TELEFONO_INVALIDO)
        return telefono

    @field_validator("repartidor_nombre", mode="before")
    @classmethod
    def check_repartidor_nombre(cls, valor: Any, info: ValidationInfo) -> str | None:
        nombre = texto_opcional(valor)
        if nombre is None and info.data.get("repartidor_telefono"):
            raise error("repartidor_nombre", REPARTIDOR_SIN_NOMBRE)
        return nombre


class FaltanteSalida(BaseModel):
    producto_id: int
    nombre: str
    cantidad: int
    existencia: int
    faltan: int


class CondicionFaltante(BaseModel):
    campo: str
    mensaje: str


class VerificacionDespacho(BaseModel):
    """La revisión antes de despachar (E1 a E5): qué está listo y qué falta."""

    pedido_id: int
    estado: str
    modalidad_entrega: Literal["domicilio", "bodega"] | None
    # Qué acción toca ahora: despachar (domicilio), listo (bodega), entregar o ninguna.
    accion: Literal["despachar", "listo_para_recoger", "entregar"] | None
    puede_despachar: bool
    pago_pendiente: str | None
    faltantes: list[FaltanteSalida]
    condiciones_faltantes: list[CondicionFaltante]
    costo_envio: int | None
    envio_cliente: int  # RN03: lo que se le suma al pedido del cliente
    unidades: int
