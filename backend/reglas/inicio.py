"""Reglas del Inicio por rol: qué pedido, producto o deuda le pide atención a cada rol
(docs/diseno.md, "Paneles por rol").

No es una HU: cada HU nueva agrega aquí lo que aporta al Inicio (CLAUDE.md, "Panel de cada rol").
"""

from datetime import UTC, datetime

from backend.reglas.compras import ESTADO_POR_RECIBIR

ESTADOS_TERMINADOS = frozenset({"entregado", "cerrado"})
ESTADO_CUOTA_POR_FIJAR = "cuota_inicial_por_fijar"
ESTADO_ESPERANDO_CUOTA = "esperando_cuota_inicial"
PAGO_PENDIENTE = "pendiente_de_pago"

DIAS_DEUDA_ANTIGUA = 30  # Una deuda abierta con más de estos días aparece al Contador.
LIMITE_LISTA_INICIO = 5  # Filas de cada lista corta del Inicio.


def pedido_en_curso(estado: str) -> bool:
    """Un pedido sigue en curso hasta que se entrega o se cierra."""
    return estado not in ESTADOS_TERMINADOS


def cuota_inicial_por_fijar(estado: str) -> bool:
    """Crédito desde $100.000 al que la Dueña aún no le fija el valor de la cuota (RN01, HU04)."""
    return estado == ESTADO_CUOTA_POR_FIJAR


def esperando_cuota_inicial(estado: str) -> bool:
    """Crédito desde $100.000 con la cuota fijada que aún no se paga (RN01, HU04)."""
    return estado == ESTADO_ESPERANDO_CUOTA


def contado_sin_pagar(modalidad_pago: str, estado_pago: str | None, estado: str) -> bool:
    """Pedido de contado en curso cuyo pago la Dueña aún no confirma (HU09)."""
    return modalidad_pago == "contado" and estado_pago == PAGO_PENDIENTE and pedido_en_curso(estado)


# Estados en los que la compra al proveedor aún no se ha autorizado (HU05).
ESTADOS_ANTES_DE_AUTORIZAR = frozenset(
    {"registrado", "cuota_inicial_por_fijar", "esperando_cuota_inicial", "cuota_inicial_abonada"}
)


def necesita_compra(requiere_compra: bool, estado: str) -> bool:
    """Pedido con faltantes de inventario cuya compra al proveedor aún no se autoriza (HU02).
    Al autorizarse (HU05) sus compras pasan a contarse en *Compras por recibir* (HU07)."""
    return requiere_compra and estado in ESTADOS_ANTES_DE_AUTORIZAR


def compra_por_recibir(estado: str) -> bool:
    """Compra al proveedor que aún no llega a la bodega: la Dueña registra su llegada (HU07)."""
    return estado == ESTADO_POR_RECIBIR


def dias_desde(fecha: datetime, ahora: datetime) -> int:
    """Días completos entre `fecha` y `ahora`. Una fecha sin zona se toma como UTC."""
    if fecha.tzinfo is None:
        fecha = fecha.replace(tzinfo=UTC)
    if ahora.tzinfo is None:
        ahora = ahora.replace(tzinfo=UTC)
    return max((ahora - fecha).days, 0)


def deuda_antigua(creada_en: datetime, ahora: datetime) -> bool:
    """Deuda abierta hace más de 30 días. Cuando exista HU14 se medirá desde el último abono."""
    return dias_desde(creada_en, ahora) > DIAS_DEUDA_ANTIGUA
