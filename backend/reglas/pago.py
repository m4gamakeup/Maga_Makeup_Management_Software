"""Reglas de los pagos de un pedido: cuota inicial (HU04) y medios de pago (RN04).

La cuota inicial se paga en un solo pago por su valor completo (HU04 E3, E4): ni menos ni más.
"""

from datetime import date

from backend.reglas.constantes import MEDIOS_PAGO

TIPO_CUOTA_INICIAL = "cuota_inicial"
MEDIO_EFECTIVO = "efectivo"


def medio_valido(medio: str) -> bool:
    """RN04: efectivo o transferencia (Bancolombia o Nequi)."""
    return medio in MEDIOS_PAGO


def requiere_comprobante(medio: str) -> bool:
    """RN04, HU04 E5: un pago por transferencia exige el número de comprobante."""
    return medio != MEDIO_EFECTIVO


def pago_cuota_completo(valor: int, cuota_inicial: int) -> bool:
    """HU04 E3, E4: el pago de la cuota inicial es único y por su valor exacto."""
    return valor == cuota_inicial


def fecha_pago_valida(fecha: date, hoy: date) -> bool:
    """La fecha del pago puede ser de hoy o anterior, nunca futura (decisión de Sergio, 15 dic)."""
    return fecha <= hoy
