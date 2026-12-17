"""Salidas de cartera (HU10). Dinero en pesos enteros."""

from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field, ValidationInfo, field_validator

from backend.reglas.cartera import (
    ABONO_NO_POSITIVO,
    FALTA_COMPROBANTE,
    MEDIO_NO_VALIDO,
    medio_valido,
    requiere_comprobante,
)
from backend.schemas.envios import UltimoEnvio
from backend.schemas.pedidos import ClienteResumen, LineaSalida
from backend.schemas.validacion import entero_obligatorio, error, texto_opcional

EstadoDeuda = Literal["abierta", "cerrada"]
SituacionEstadoCuenta = Literal["sin_movimientos", "al_dia", "con_saldo"]


class DeudaSalida(BaseModel):
    """Una deuda con su pedido y productos (E1, E2): saldo = valor_total + envío − cuota."""

    id: int
    pedido_id: int
    pedido_estado: str
    creada_en: datetime
    valor_total: int
    cuota_inicial: int
    costo_envio: int
    saldo: int
    estado: EstadoDeuda
    productos: list[LineaSalida]


class DeudasCliente(BaseModel):
    """Deudas de un cliente, la más antigua primero, y su saldo total (E3, E5)."""

    cliente: ClienteResumen
    saldo_total: int
    deudas: list[DeudaSalida]


class DeudaEnLista(BaseModel):
    id: int
    cliente: ClienteResumen
    pedido_id: int
    pedido_estado: str
    creada_en: datetime
    valor_total: int
    saldo: int
    estado: EstadoDeuda


class Deudor(BaseModel):
    """Un cliente de la lista de deudores (HU13, E3): dónde cobrarle y cuánto debe en total."""

    cliente: ClienteResumen
    direccion_trabajo: str
    numero_local: str | None
    saldo: int
    deudas: int


MedioPago = Literal["efectivo", "transferencia_bancolombia", "transferencia_nequi"]


class AbonoSalida(BaseModel):
    """Un abono a una deuda (HU14)."""

    id: int
    valor: int
    fecha: datetime
    medio: str
    comprobante: str | None = None


class AbonoNuevo(BaseModel):
    """Datos para registrar un abono (HU14). Que no supere el saldo lo valida el servicio, que
    lee el saldo con la deuda bloqueada (E4)."""

    valor: int = Field(None, validate_default=True)
    medio: MedioPago = Field(None, validate_default=True)
    comprobante: str | None = Field(None, validate_default=True)

    @field_validator("valor", mode="before")
    @classmethod
    def check_valor(cls, valor: Any) -> int:
        numero = entero_obligatorio(valor, "valor", ABONO_NO_POSITIVO, ABONO_NO_POSITIVO)
        if numero <= 0:
            raise error("valor", ABONO_NO_POSITIVO)
        return numero

    @field_validator("medio", mode="before")
    @classmethod
    def check_medio(cls, valor: Any) -> str:
        if not isinstance(valor, str) or not medio_valido(valor):
            raise error("medio", MEDIO_NO_VALIDO)
        return valor

    @field_validator("comprobante", mode="before")
    @classmethod
    def check_comprobante(cls, valor: Any, info: ValidationInfo) -> str | None:
        """RN04: la transferencia exige comprobante; en efectivo no se guarda."""
        medio = info.data.get("medio")
        if medio is None:  # el medio ya falló: su error basta
            return None
        if not requiere_comprobante(medio):
            return None
        comprobante = texto_opcional(valor)
        if not comprobante:
            raise error("comprobante", FALTA_COMPROBANTE)
        return comprobante


class AbonoRegistrado(BaseModel):
    """Respuesta al registrar un abono: el abono y cómo quedó la deuda (E1, E3)."""

    abono: AbonoSalida
    deuda_id: int
    pedido_id: int
    saldo_anterior: int
    saldo: int
    saldada: bool
    # HU16 (RN08): qué cerró el abono y cuánto sigue debiendo el cliente en sus otras deudas.
    deuda_cerrada: bool = False
    pedido_cerrado: bool = False
    saldo_cliente: int = 0


class CompraEstadoCuenta(BaseModel):
    """Una compra a crédito en el estado de cuenta (HU11, E1): su valor, lo pagado y su saldo.

    valor_compra = valor_total + costo_envio; saldo = valor_compra − cuota_inicial − abonos.
    """

    deuda_id: int
    pedido_id: int
    fecha_compra: datetime
    productos: list[LineaSalida]
    valor_total: int
    costo_envio: int
    valor_compra: int
    cuota_inicial: int
    abonos: list[AbonoSalida]
    saldo: int
    estado: EstadoDeuda
    cerrada_en: datetime | None = None  # HU16 E6: cuándo se cerró la deuda


TipoMovimiento = Literal["compra", "cuota_inicial", "abono", "compra_contado", "pago_contado"]


class MovimientoEstadoCuenta(BaseModel):
    """Un movimiento del estado de cuenta (HU15): una compra a crédito (cargo), la cuota inicial
    pagada o un abono, con el saldo del cliente justo después (RN07)."""

    fecha: datetime
    tipo: TipoMovimiento
    pedido_id: int
    deuda_id: int | None  # None en los pedidos de contado (no generan deuda)
    cargo: int  # lo que sumó al saldo (la compra, a crédito o de contado)
    abono: int  # lo que restó al saldo (cuota inicial y abonos)
    saldo: int
    medio: str | None = None


class PedidoEnCurso(BaseModel):
    """Un pedido del cliente que aún no mueve su saldo (decisión de Sergio, 17 dic 2026): de
    contado sin pagar, o a crédito antes de generar su deuda (cuota inicial o entrega pendiente).
    Aparece en el estado de cuenta como registro, sin sumar al saldo pendiente."""

    pedido_id: int
    fecha: datetime
    modalidad_pago: str
    estado: str
    estado_pago: str | None
    valor: int  # total + envío a cargo del cliente (RN03)
    productos: list[LineaSalida]


class EstadoCuenta(BaseModel):
    """Estado de cuenta de un cliente (HU11, HU15, RN07): compras por fecha, la más antigua
    primero, y todos sus movimientos ordenados por fecha con el saldo después de cada uno."""

    cliente: ClienteResumen
    fecha_consulta: datetime
    situacion: SituacionEstadoCuenta
    saldo_total: int
    compras: list[CompraEstadoCuenta]
    movimientos: list[MovimientoEstadoCuenta] = []
    # Decisión de Sergio (17 dic 2026): todos los pedidos quedan registrados. Los de contado
    # pagados van en `movimientos`; los que aún no mueven el saldo, aquí.
    pedidos_contado: int = 0
    pedidos_en_curso: list[PedidoEnCurso] = []
    # HU12 E3: el último estado de cuenta enviado por WhatsApp (lo llena el router).
    ultimo_envio: UltimoEnvio | None = None
