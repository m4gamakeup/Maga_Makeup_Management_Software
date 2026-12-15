"""Reglas de los pagos de un pedido: cuota inicial (HU04), contado (HU09) y medios (RN04).

La cuota inicial se paga en un solo pago por su valor completo (HU04 E3, E4): ni menos ni más.
El pago de contado también es único y exacto: el total del pedido más el envío que le toca al
cliente (RN03), si ya se conoce (decisión de Sergio, 15 dic 2026).
"""

from datetime import date

from backend.reglas.constantes import MEDIOS_PAGO
from backend.reglas.envio import envio_cargado_al_cliente

TIPO_CUOTA_INICIAL = "cuota_inicial"
TIPO_CONTADO = "contado"
MEDIO_EFECTIVO = "efectivo"

# pedidos.estado_pago (solo contado, HU09).
PAGO_PENDIENTE = "pendiente_de_pago"
PAGO_PAGADO = "pagado"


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


def espera_pago_contado(modalidad_pago: str, estado_pago: str | None) -> bool:
    """HU09 E1: un pedido de contado sigue Pendiente de pago hasta que la Dueña registra el pago."""
    return modalidad_pago == "contado" and estado_pago == PAGO_PENDIENTE


def valor_pago_contado(total: int, costo_envio: int | None, unidades: int) -> int:
    """HU09: lo que paga el cliente de contado: el total más el envío que le toca (RN03)."""
    return total + envio_cargado_al_cliente(costo_envio, unidades)


def pago_contado_completo(valor: int, esperado: int) -> bool:
    """HU09 E2: el pago de contado es único y por el valor exacto del pedido."""
    return valor == esperado
