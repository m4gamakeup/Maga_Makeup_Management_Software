"""Reglas del despacho y la entrega (HU08, RN03).

Antes de despachar un pedido se verifican (docs/CONTEXTO.md, "Confirmadas"):
- el pago: contado con el pago confirmado (HU09) y crédito desde $100.000 con la cuota inicial
  abonada (HU04) (E3);
- las existencias de hoy, no las que había al registrar el pedido (E4);
- las condiciones de entrega: modalidad, fecha y hora acordadas y, a domicilio, la dirección y
  el costo del envío (E5).
"""

from dataclasses import dataclass
from datetime import datetime

from backend.reglas.envio import envio_cargado_al_cliente
from backend.reglas.pedido import requiere_cuota_inicial

DOMICILIO = "domicilio"
BODEGA = "bodega"
DESPACHADO = "despachado"
LISTO_PARA_RECOGER = "listo_para_recoger"
ENTREGADO = "entregado"

# Desde dónde se despacha: con el pago al día y antes de salir de la bodega. "Autorizado" es un
# crédito cuya compra al proveedor ya se autorizó (HU05): su cuota, si la pedía, está abonada.
ESTADOS_PARA_DESPACHAR = frozenset({"registrado", "cuota_inicial_abonada", "autorizado"})
ESTADOS_CUOTA_PENDIENTE = frozenset({"cuota_inicial_por_fijar", "esperando_cuota_inicial"})
ESTADOS_PARA_ENTREGAR = frozenset({DESPACHADO, LISTO_PARA_RECOGER})
# Las condiciones de entrega se pueden cambiar mientras el pedido no haya salido.
ESTADOS_CON_ENTREGA_EDITABLE = ESTADOS_PARA_DESPACHAR | ESTADOS_CUOTA_PENDIENTE

NOMBRES_ESTADO = {
    "registrado": "Registrado",
    "cuota_inicial_por_fijar": "Cuota inicial por fijar",
    "esperando_cuota_inicial": "Esperando cuota inicial",
    "cuota_inicial_abonada": "Cuota Inicial Abonada",
    "autorizado": "Autorizado",
    "listo_para_recoger": "Listo para recoger",
    "despachado": "Despachado",
    "entregado": "Entregado",
    "cerrado": "Cerrado",
}

FALTA_PAGO_CONTADO = "Falta confirmar el pago de contado."
FALTA_CUOTA_INICIAL = "Falta abonar la cuota inicial."
FALTA_MODALIDAD = "Elige domicilio o recoger en bodega."
FALTA_FECHA = "Escribe la fecha y hora acordadas para la entrega."
FALTA_DIRECCION = "Escribe la dirección de entrega."
FALTA_COSTO_ENVIO = "Escribe el costo del envío (0 si no tiene costo)."


@dataclass(frozen=True)
class LineaDespacho:
    producto_id: int
    nombre: str
    cantidad: int
    existencia: int


@dataclass(frozen=True)
class Faltante:
    producto_id: int
    nombre: str
    cantidad: int
    existencia: int

    @property
    def faltan(self) -> int:
        return self.cantidad - self.existencia


def pago_pendiente(
    modalidad_pago: str, total: int, estado: str, estado_pago: str | None
) -> str | None:
    """E3: el pago que falta para despachar, o None si está al día."""
    if modalidad_pago == "contado" and estado_pago != "pagado":
        return FALTA_PAGO_CONTADO
    if requiere_cuota_inicial(modalidad_pago, total) and estado in ESTADOS_CUOTA_PENDIENTE:
        return FALTA_CUOTA_INICIAL
    return None


def productos_sin_existencia(lineas: list[LineaDespacho]) -> list[Faltante]:
    """E4: los productos cuya existencia de hoy no alcanza para lo pedido."""
    return [
        Faltante(linea.producto_id, linea.nombre, linea.cantidad, linea.existencia)
        for linea in lineas
        if linea.existencia < linea.cantidad
    ]


def condiciones_faltantes(
    modalidad_entrega: str | None,
    fecha_entrega_acordada: datetime | None,
    direccion_entrega: str | None,
    costo_envio: int | None,
) -> dict[str, str]:
    """E5: qué condición de entrega falta, por campo. Vacío si están completas."""
    faltan: dict[str, str] = {}
    if modalidad_entrega not in (DOMICILIO, BODEGA):
        faltan["modalidad_entrega"] = FALTA_MODALIDAD
    if fecha_entrega_acordada is None:
        faltan["fecha_entrega_acordada"] = FALTA_FECHA
    if modalidad_entrega == DOMICILIO:
        if not (direccion_entrega or "").strip():
            faltan["direccion_entrega"] = FALTA_DIRECCION
        if costo_envio is None:
            faltan["costo_envio"] = FALTA_COSTO_ENVIO
    return faltan


def estado_tras_despacho(modalidad_entrega: str) -> str:
    """E1: a domicilio sale con el repartidor (Despachado); E2: en bodega queda Listo para
    recoger."""
    return DESPACHADO if modalidad_entrega == DOMICILIO else LISTO_PARA_RECOGER


def costo_envio_del_pedido(modalidad_entrega: str | None, costo_envio: int | None) -> int | None:
    """E2: recoger en bodega no tiene envío. A domicilio, el costo que escribió la Dueña."""
    if modalidad_entrega == BODEGA:
        return 0
    return costo_envio


def envio_que_paga_el_cliente(
    modalidad_entrega: str | None, costo_envio: int | None, unidades: int
) -> int:
    """E1 y RN03: con menos de 2 unidades el envío se le suma al pedido del cliente; con 2 o
    más lo asume la Dueña. En bodega, $0."""
    return envio_cargado_al_cliente(
        costo_envio_del_pedido(modalidad_entrega, costo_envio), unidades
    )


def se_puede_despachar(estado: str) -> bool:
    return estado in ESTADOS_PARA_DESPACHAR or estado in ESTADOS_CUOTA_PENDIENTE


def se_puede_entregar(estado: str) -> bool:
    return estado in ESTADOS_PARA_ENTREGAR


def nombre_estado(estado: str) -> str:
    return NOMBRES_ESTADO.get(estado, estado)


def listo_para_despachar(
    estado: str,
    modalidad_pago: str,
    total: int,
    estado_pago: str | None,
    lineas: list[LineaDespacho],
    modalidad_entrega: str | None,
    fecha_entrega_acordada: datetime | None,
    direccion_entrega: str | None,
    costo_envio: int | None,
) -> bool:
    """Inicio de la Dueña: el pedido ya cumple todo para salir (E1, E2) y solo falta despacharlo."""
    return (
        estado in ESTADOS_PARA_DESPACHAR
        and pago_pendiente(modalidad_pago, total, estado, estado_pago) is None
        and not productos_sin_existencia(lineas)
        and not condiciones_faltantes(
            modalidad_entrega,
            fecha_entrega_acordada,
            direccion_entrega,
            costo_envio_del_pedido(modalidad_entrega, costo_envio),
        )
    )
