"""Reglas de cartera: cuándo nace una deuda, con qué saldo, cómo se lee el estado de cuenta,
quién es deudor y cuándo un abono es válido (HU10, HU11, HU13, HU14, RN01, RN04, RN05, RN07,
RN08).

Momentos (docs/CONTEXTO.md, "Cuándo nace la deuda"):
- Contado, cualquier valor: nunca.
- Crédito con total < $100.000: cuando el pedido pasa a Entregado.
- Crédito con total ≥ $100.000: cuando se paga completa la cuota inicial (Cuota Inicial Abonada).
"""

from collections.abc import Iterable
from dataclasses import dataclass
from datetime import datetime

from backend.reglas.constantes import MEDIOS_PAGO
from backend.reglas.pedido import requiere_cuota_inicial

ESTADO_ENTREGADO = "entregado"
ESTADO_CUOTA_INICIAL_ABONADA = "cuota_inicial_abonada"

# Situación del estado de cuenta de un cliente (HU11).
SIN_MOVIMIENTOS = "sin_movimientos"  # E4: nunca ha tenido deudas
AL_DIA = "al_dia"  # E3: tuvo deudas y todas quedaron en $0
CON_SALDO = "con_saldo"  # E1: debe algo


def momento_de_deuda(modalidad_pago: str, total: int) -> str | None:
    """Estado del pedido en el que nace su deuda, o None si nunca la genera (contado)."""
    if modalidad_pago != "credito":
        return None
    if requiere_cuota_inicial(modalidad_pago, total):
        return ESTADO_CUOTA_INICIAL_ABONADA
    return ESTADO_ENTREGADO


def genera_deuda(modalidad_pago: str, total: int, estado_nuevo: str) -> bool:
    """True si al pasar a `estado_nuevo` el pedido debe generar su deuda."""
    momento = momento_de_deuda(modalidad_pago, total)
    return momento is not None and momento == estado_nuevo


def saldo_inicial(total: int, cuota_inicial: int = 0, envio_cargado: int = 0) -> int:
    """Saldo con el que nace la deuda: total + envío cargado − cuota inicial (E2)."""
    return total + envio_cargado - cuota_inicial


def saldo_cliente(saldos_abiertos: Iterable[int]) -> int:
    """Saldo total del cliente: suma de los saldos de sus deudas abiertas (E5, RN07)."""
    return sum(saldos_abiertos)


def es_deudor(saldo_total: int) -> bool:
    """El cliente está en la lista de deudores si su saldo total es mayor a $0 (HU13, RN08).

    La lista no se guarda: se arma en cada consulta con las deudas abiertas, así el cliente entra
    solo cuando nace su deuda (E1), no se repite si tiene varias (E2) y sale solo cuando el saldo
    llega a $0 (HU16).
    """
    return saldo_total > 0


def valor_compra(valor_total: int, costo_envio: int = 0) -> int:
    """Lo que se le cobró al cliente por una compra a crédito: productos más el envío que le
    tocó pagar (RN03). Es el cargo con el que aparece la compra en el estado de cuenta (HU11)."""
    return valor_total + costo_envio


def situacion_estado_cuenta(cantidad_deudas: int, saldo_total: int, otros_pedidos: int = 0) -> str:
    """Cómo está el cliente según su estado de cuenta (HU11, E1, E3, E4). `otros_pedidos`:
    pedidos que no generaron deuda (contado o crédito en curso); con ellos el cliente ya tiene
    estado de cuenta aunque no deba nada (decisión de Sergio, 17 dic 2026)."""
    if cantidad_deudas == 0 and otros_pedidos == 0:
        return SIN_MOVIMIENTOS
    if saldo_total == 0:
        return AL_DIA
    return CON_SALDO


# --- HU14 · Abonos (RN04, RN05) ---------------------------------------------------------------

MEDIO_EFECTIVO = "efectivo"
ABONO_NO_POSITIVO = "El abono debe ser mayor a $0."
FALTA_COMPROBANTE = "Escribe el número de comprobante de la transferencia."
MEDIO_NO_VALIDO = "El medio de pago debe ser efectivo o transferencia (Bancolombia o Nequi)."


def _pesos(valor: int) -> str:
    return f"$ {valor:,}".replace(",", ".")


def abono_mayor_que_saldo(saldo: int) -> str:
    return f"El abono no puede ser mayor que el saldo pendiente ({_pesos(saldo)})."


def validar_abono(valor: int, saldo: int) -> str | None:
    """RN05 (HU14 E4): válido si 0 < abono <= saldo. Devuelve el motivo del rechazo o None."""
    if valor <= 0:
        return ABONO_NO_POSITIVO
    if valor > saldo:
        return abono_mayor_que_saldo(saldo)
    return None


def saldo_tras_abono(saldo: int, valor: int) -> int:
    """RN05 (HU14 E1): saldo nuevo = saldo anterior − abono."""
    return saldo - valor


def medio_valido(medio: str) -> bool:
    """RN04 (HU14 E2): efectivo o transferencia Bancolombia o Nequi."""
    return medio in MEDIOS_PAGO


def requiere_comprobante(medio: str) -> bool:
    """RN04: toda transferencia exige el número de comprobante."""
    return medio != MEDIO_EFECTIVO


def deuda_saldada(saldo: int) -> bool:
    """HU14 E3: con saldo $0 se inicia el cierre automático de la deuda (HU16, RN08)."""
    return saldo == 0


# --- HU16 · Cierre de deuda (RN08) ------------------------------------------------------------
#
# Cuando el saldo de una deuda llega a $0 (HU14 E3) la deuda se cierra sola. El pedido pasa a
# Cerrado solo si ya se entregó: un crédito desde $100.000 tiene deuda desde que paga la cuota
# inicial, así que puede quedar pagado antes de despacharse (decisión de Alejandro, 15 dic 2026).
# Ese pedido sigue su camino y se cierra cuando se registra la entrega (HU08).
#
# La lista de deudores no se toca: se arma con las deudas abiertas con saldo (HU13), así que el
# cliente sale solo cuando ya no debe nada y vuelve solo si le nace otra deuda.

ESTADO_DEUDA_ABIERTA = "abierta"
ESTADO_DEUDA_CERRADA = "cerrada"
ESTADO_PEDIDO_CERRADO = "cerrado"


def cerrar_deuda_ahora(estado_deuda: str, saldo: int) -> bool:
    """HU16 E1 a E3: una deuda abierta se cierra cuando su saldo llega a $0; si queda saldo, no."""
    return estado_deuda == ESTADO_DEUDA_ABIERTA and deuda_saldada(saldo)


def cerrar_pedido_al_saldar(estado_pedido: str) -> bool:
    """HU16 E1, E5: al cerrar su deuda, el pedido pasa a Cerrado solo si ya se entregó."""
    return estado_pedido == ESTADO_ENTREGADO


def cerrar_pedido_al_entregar(estado_deuda: str | None) -> bool:
    """HU16 E5: un pedido cuya deuda ya está cerrada pasa a Cerrado apenas se entrega."""
    return estado_deuda == ESTADO_DEUDA_CERRADA


# --- HU15 · Movimientos del estado de cuenta (RN07) ----------------------------------------
#
# El estado de cuenta se arma en cada consulta con todo lo que movió el saldo del cliente:
# cada compra a crédito (cargo), la cuota inicial pagada y cada abono. Nadie lo edita a mano:
# una deuda nueva (HU10) o un abono (HU14) aparecen solos la próxima vez que se consulta.

MOVIMIENTO_COMPRA = "compra"
MOVIMIENTO_CUOTA_INICIAL = "cuota_inicial"
MOVIMIENTO_ABONO = "abono"
# Decisión de Sergio (17 dic 2026): el estado de cuenta es el registro de TODOS los pedidos del
# cliente. Un pedido de contado ya pagado entra como compra (cargo) y su pago (abono) por el
# mismo valor: el saldo sube y vuelve a bajar, así que no cambia lo que debe.
MOVIMIENTO_COMPRA_CONTADO = "compra_contado"
MOVIMIENTO_PAGO_CONTADO = "pago_contado"

_CARGOS = frozenset({MOVIMIENTO_COMPRA, MOVIMIENTO_COMPRA_CONTADO})

# Si dos movimientos tienen la misma fecha, primero la compra, luego su cuota o su pago, luego
# los abonos.
_ORDEN_MOVIMIENTO = {
    MOVIMIENTO_COMPRA: 0,
    MOVIMIENTO_COMPRA_CONTADO: 0,
    MOVIMIENTO_CUOTA_INICIAL: 1,
    MOVIMIENTO_PAGO_CONTADO: 1,
    MOVIMIENTO_ABONO: 2,
}


@dataclass(frozen=True)
class Movimiento:
    """Algo que movió el saldo del cliente. `valor` siempre positivo: la compra lo suma y la
    cuota inicial y los abonos lo restan. `fecha` es comparable (todas con zona horaria)."""

    fecha: datetime
    tipo: str
    pedido_id: int
    deuda_id: int | None
    valor: int
    medio: str | None = None
    id: int = 0


def es_cargo(tipo: str) -> bool:
    """La compra (a crédito o de contado) es un cargo y sube el saldo; la cuota inicial, el pago
    de contado y los abonos lo bajan."""
    return tipo in _CARGOS


def movimientos_con_saldo(movimientos: Iterable[Movimiento]) -> list[tuple[Movimiento, int]]:
    """HU15 E1 a E3: todos los movimientos ordenados por fecha (el más antiguo primero), cada
    uno con el saldo del cliente justo después de él. El último saldo es el saldo total."""
    ordenados = sorted(
        movimientos,
        key=lambda m: (m.fecha, _ORDEN_MOVIMIENTO[m.tipo], m.pedido_id, m.id),
    )
    saldo = 0
    resultado: list[tuple[Movimiento, int]] = []
    for movimiento in ordenados:
        saldo += movimiento.valor if es_cargo(movimiento.tipo) else -movimiento.valor
        resultado.append((movimiento, saldo))
    return resultado
