from datetime import date, datetime
from typing import Any, Literal

from pydantic import BaseModel, Field, field_validator

from backend.reglas.constantes import MODALIDADES_ENTREGA, MODALIDADES_PAGO
from backend.reglas.pago import medio_valido
from backend.reglas.pedido import cuota_inicial_valida
from backend.schemas.validacion import entero_obligatorio, error, texto_opcional

ModalidadPago = Literal["contado", "credito"]
ModalidadEntrega = Literal["domicilio", "bodega"]
MedioPago = Literal["efectivo", "transferencia_bancolombia", "transferencia_nequi"]

MENSAJES = {
    "cliente_id": "Selecciona un cliente.",
    "lineas": "Agrega al menos un producto.",
    "producto_id": "Elige el producto.",
    "cantidad": "La cantidad debe ser mayor a 0.",
    "modalidad_pago": "Elige la modalidad de pago: contado o crédito.",
    "modalidad_entrega": "Elige domicilio o recoger en bodega.",
    # HU04
    "cuota_inicial": "La cuota inicial debe estar entre $10.000 y $100.000",
    "cuota_inicial_falta": "Escribe el valor de la cuota inicial.",
    "valor": "Escribe el valor del pago.",
    "fecha": "Escribe la fecha del pago.",
    "medio": "Elige el medio de pago: efectivo, Bancolombia o Nequi.",
}


def _cuota_inicial(valor: Any, obligatoria: bool) -> int | None:
    """HU04 E1, E2: entero de $10.000 a $100.000 (RN01). Vacío es válido solo al registrar."""
    if valor in (None, "") and not obligatoria:
        return None
    cuota = entero_obligatorio(
        valor, "cuota_inicial", MENSAJES["cuota_inicial_falta"], MENSAJES["cuota_inicial"]
    )
    if not cuota_inicial_valida(cuota):
        raise error("cuota_inicial", MENSAJES["cuota_inicial"])
    return cuota


def _id_obligatorio(valor: Any, campo: str) -> int:
    """Un id es un entero positivo (1, 2, 3...); cualquier otra cosa pide elegir el registro."""
    identificador = entero_obligatorio(valor, campo, MENSAJES[campo], MENSAJES[campo])
    if identificador <= 0:
        raise error(campo, MENSAJES[campo])
    return identificador


class LineaNueva(BaseModel):
    producto_id: int = Field(None, validate_default=True)
    cantidad: int = Field(None, validate_default=True)

    @field_validator("producto_id", mode="before")
    @classmethod
    def check_producto(cls, valor: Any) -> int:
        return _id_obligatorio(valor, "producto_id")

    @field_validator("cantidad", mode="before")
    @classmethod
    def check_cantidad(cls, valor: Any) -> int:
        cantidad = entero_obligatorio(
            valor, "cantidad", MENSAJES["cantidad"], "La cantidad debe ser un número entero."
        )
        if cantidad <= 0:
            raise error("cantidad", MENSAJES["cantidad"])
        return cantidad


class PedidoNuevo(BaseModel):
    """Datos para registrar un pedido (HU01, E1 y E2). El total lo calcula el backend."""

    cliente_id: int = Field(None, validate_default=True)
    modalidad_pago: ModalidadPago = Field(None, validate_default=True)
    lineas: list[LineaNueva] = Field(None, validate_default=True)
    modalidad_entrega: ModalidadEntrega | None = None
    direccion_entrega: str | None = None
    fecha_entrega_acordada: datetime | None = None
    # HU04 E1: la cuota se puede fijar al registrar (solo crédito desde $100.000) o después.
    cuota_inicial: int | None = None

    @field_validator("cliente_id", mode="before")
    @classmethod
    def check_cliente(cls, valor: Any) -> int:
        return _id_obligatorio(valor, "cliente_id")

    @field_validator("modalidad_pago", mode="before")
    @classmethod
    def check_modalidad_pago(cls, valor: Any) -> str:
        if valor not in MODALIDADES_PAGO:
            raise error("modalidad_pago", MENSAJES["modalidad_pago"])
        return valor

    @field_validator("lineas", mode="before")
    @classmethod
    def check_lineas(cls, valor: Any) -> Any:
        if not valor or not isinstance(valor, list):
            raise error("lineas", MENSAJES["lineas"])
        return valor

    @field_validator("modalidad_entrega", mode="before")
    @classmethod
    def check_modalidad_entrega(cls, valor: Any) -> str | None:
        if valor in (None, ""):
            return None
        if valor not in MODALIDADES_ENTREGA:
            raise error("modalidad_entrega", MENSAJES["modalidad_entrega"])
        return valor

    @field_validator("direccion_entrega", mode="before")
    @classmethod
    def check_direccion(cls, valor: Any) -> str | None:
        return texto_opcional(valor)

    @field_validator("cuota_inicial", mode="before")
    @classmethod
    def check_cuota_inicial(cls, valor: Any) -> int | None:
        return _cuota_inicial(valor, obligatoria=False)


class CuotaInicialNueva(BaseModel):
    """HU04 E1, E2: fijar (o corregir antes de pagarla) la cuota inicial de un pedido."""

    cuota_inicial: int = Field(None, validate_default=True)

    @field_validator("cuota_inicial", mode="before")
    @classmethod
    def check_cuota_inicial(cls, valor: Any) -> int:
        return _cuota_inicial(valor, obligatoria=True)  # type: ignore[return-value]


class PagoCuotaNuevo(BaseModel):
    """HU04 E3 a E5: pago de la cuota inicial, único y por su valor completo.

    Que el valor sea el de la cuota, que la fecha no sea futura y que la transferencia traiga
    comprobante lo revisa el servicio con `backend/reglas/pago.py`.
    """

    valor: int = Field(None, validate_default=True)
    fecha: date = Field(None, validate_default=True)
    medio: MedioPago = Field(None, validate_default=True)
    comprobante: str | None = None

    @field_validator("valor", mode="before")
    @classmethod
    def check_valor(cls, valor: Any) -> int:
        return entero_obligatorio(
            valor, "valor", MENSAJES["valor"], "El valor del pago debe ser un número entero."
        )

    @field_validator("fecha", mode="before")
    @classmethod
    def check_fecha(cls, valor: Any) -> Any:
        if valor in (None, ""):
            raise error("fecha", MENSAJES["fecha"])
        return valor

    @field_validator("medio", mode="before")
    @classmethod
    def check_medio(cls, valor: Any) -> str:
        if not isinstance(valor, str) or not medio_valido(valor):
            raise error("medio", MENSAJES["medio"])
        return valor

    @field_validator("comprobante", mode="before")
    @classmethod
    def check_comprobante(cls, valor: Any) -> str | None:
        return texto_opcional(valor)


class PagoContadoNuevo(PagoCuotaNuevo):
    """HU09 E2, E3: pago de un pedido de contado: valor, fecha, medio y comprobante si es
    transferencia (RN04). Mismos campos y mensajes que el pago de la cuota inicial (HU04)."""


class PedidoParaCalcular(BaseModel):
    """Pedido en armado, para calcular su total y si requiere cuota inicial (HU03). No se guarda.

    La modalidad de pago es opcional: mientras no se elija, no se sabe si hay cuota inicial.
    """

    lineas: list[LineaNueva] = Field(None, validate_default=True)
    modalidad_pago: ModalidadPago | None = None

    @field_validator("lineas", mode="before")
    @classmethod
    def check_lineas(cls, valor: Any) -> Any:
        if not valor or not isinstance(valor, list):
            raise error("lineas", MENSAJES["lineas"])
        return valor

    @field_validator("modalidad_pago", mode="before")
    @classmethod
    def check_modalidad_pago(cls, valor: Any) -> str | None:
        if valor in (None, ""):
            return None
        if valor not in MODALIDADES_PAGO:
            raise error("modalidad_pago", MENSAJES["modalidad_pago"])
        return valor


class LineaCalculada(BaseModel):
    producto_id: int
    cantidad: int
    valor_unitario: int
    subtotal: int
    # HU02: existencia actual del producto, si alcanza y cuántas unidades faltan.
    existencia: int
    disponible: bool
    faltantes: int


class CalculoPedido(BaseModel):
    """Total del pedido y si requiere cuota inicial (HU03, RN01).

    `requiere_cuota_inicial` es `null` mientras no se haya elegido la modalidad de pago.
    `requiere_compra` dice si algún producto no alcanza con la existencia actual (HU02).
    """

    lineas: list[LineaCalculada]
    total: int
    requiere_cuota_inicial: bool | None
    requiere_compra: bool


class ClienteResumen(BaseModel):
    id: int
    nombre: str
    telefono: str


class LineaSalida(BaseModel):
    producto_id: int
    nombre: str
    marca: str
    peso: str | None
    cantidad: int
    valor_unitario: int
    subtotal: int
    # HU02: lo verificado al guardar el pedido. Null en pedidos anteriores a HU02 y en cartera.
    existencia_al_registrar: int | None = None
    disponible: bool | None = None
    faltantes: int | None = None


class PedidoSalida(BaseModel):
    id: int  # el número del pedido (#1, #2...)
    cliente: ClienteResumen
    modalidad_pago: ModalidadPago
    estado: str
    estado_pago: str | None
    total: int
    requiere_cuota_inicial: bool
    requiere_compra: bool
    # HU05: por qué la compra no se ha autorizado (E3) o qué falta comprar a mano (sin proveedor).
    aviso_compra: str | None = None
    modalidad_entrega: ModalidadEntrega | None
    direccion_entrega: str | None
    fecha_entrega_acordada: datetime | None
    creado_en: datetime
    lineas: list[LineaSalida]
    cuota_inicial: int | None = None  # HU04: null mientras no se fije
    # HU08: envío, repartidor, despacho y entrega.
    costo_envio: int | None = None
    repartidor_nombre: str | None = None
    repartidor_telefono: str | None = None
    despachado_en: datetime | None = None
    entregado_en: datetime | None = None


class PagoSalida(BaseModel):
    id: int
    pedido_id: int
    tipo: str
    valor: int
    fecha: datetime
    medio: MedioPago
    comprobante: str | None


class PagoCuotaSalida(BaseModel):
    """Respuesta al pagar la cuota (HU04 E3): el pedido en Cuota Inicial Abonada, el pago y el
    saldo con el que nació su deuda (HU10). `saldo_deuda` es 0 si la cuota cubrió todo."""

    pedido: PedidoSalida
    pago: PagoSalida
    saldo_deuda: int


class PagoContadoSalida(BaseModel):
    """Respuesta al registrar el pago de contado (HU09 E2): el pedido ya Pagado y su pago."""

    pedido: PedidoSalida
    pago: PagoSalida


class PedidoEnLista(BaseModel):
    id: int  # el número del pedido (#1, #2...)
    cliente: ClienteResumen
    modalidad_pago: ModalidadPago
    estado: str
    estado_pago: str | None
    total: int
    requiere_compra: bool
    aviso_compra: str | None = None  # HU05, igual que en PedidoSalida
    # HU05: autorizado con productos sin proveedor; la Dueña registra esa compra a mano (HU07).
    compra_sin_proveedor: bool = False
    cantidad_productos: int
    creado_en: datetime
    cuota_inicial: int | None = None  # HU04: null mientras no se fije
    listo_para_despachar: bool = False  # HU08: cumple pago, existencias y condiciones
    # HU09: lo que se debe pagar de contado (total + envío del cliente); null si no aplica.
    valor_pago_contado: int | None = None
