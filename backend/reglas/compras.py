"""Reglas de la compra al proveedor y de la llegada de productos a la bodega (HU07).

Decisiones del Product Owner (Alejandro, 12 dic 2026): la compra se registra primero (por
recibir) y luego su llegada; en la llegada se anotan, por producto, las unidades que llegaron y
las que pasan la revisión de calidad; solo las aprobadas suben al inventario; la compra se cierra
en esa llegada aunque falten unidades.
"""

from collections.abc import Hashable, Iterable, Sequence
from dataclasses import dataclass

ESTADO_POR_RECIBIR = "por_recibir"
ESTADO_RECIBIDA = "recibida"
ESTADO_CON_NOVEDADES = "recibida_con_novedades"
ESTADOS_COMPRA = (ESTADO_POR_RECIBIR, ESTADO_RECIBIDA, ESTADO_CON_NOVEDADES)

PRODUCTO_REPETIDO = "Este producto ya está en la compra. Cambia su cantidad en lugar de repetirlo."
RECIBIDAS_DE_MAS = (
    "No pueden llegar más unidades de las compradas ({compradas}). "
    "Si llegaron más, regístralas en otra compra."
)
APROBADAS_DE_MAS = "No pueden pasar la revisión más unidades de las que llegaron ({recibidas})."
OBSERVACIONES_OBLIGATORIAS = "Cuenta por qué se rechazaron las unidades."
LLEGADA_VACIA = "Registra al menos una unidad que haya llegado."


@dataclass(frozen=True)
class LineaLlegada:
    """Lo que se compró de un producto y lo que llegó de él."""

    comprada: int
    recibida: int
    aprobada: int


def primer_repetido(valores: Sequence[Hashable]) -> int | None:
    """Posición de la primera línea cuyo producto ya estaba antes en la compra, o None."""
    vistos: set[Hashable] = set()
    for posicion, valor in enumerate(valores):
        if valor in vistos:
            return posicion
        vistos.add(valor)
    return None


def total_compra(lineas: Iterable[tuple[int, int]]) -> int:
    """Valor de la compra: suma de cantidad × precio de compra de cada producto, en pesos."""
    return sum(cantidad * precio for cantidad, precio in lineas)


def unidades_faltantes(comprada: int, recibida: int) -> int:
    """E3: unidades que se compraron y no llegaron."""
    return max(comprada - recibida, 0)


def unidades_rechazadas(recibida: int, aprobada: int) -> int:
    """E4: unidades que llegaron y no pasaron la revisión de calidad."""
    return max(recibida - aprobada, 0)


def unidades_que_suben(aprobada: int) -> int:
    """E1, E3 y E4: al inventario solo suben las unidades que pasan la revisión de calidad."""
    return aprobada


def error_en_linea_de_llegada(
    comprada: int, recibida: int, aprobada: int, observaciones: str | None
) -> tuple[str, str] | None:
    """Campo y mensaje del primer problema de un producto en la llegada, o None si está bien.

    Que las cantidades sean enteros no negativos lo valida el esquema (E5); aquí se cruzan con lo
    que se compró.
    """
    if recibida > comprada:
        return "cantidad_recibida", RECIBIDAS_DE_MAS.format(compradas=comprada)
    if aprobada > recibida:
        return "cantidad_aprobada", APROBADAS_DE_MAS.format(recibidas=recibida)
    if unidades_rechazadas(recibida, aprobada) > 0 and not (observaciones or "").strip():
        return "observaciones", OBSERVACIONES_OBLIGATORIAS
    return None


def llegada_vacia(recibidas: Iterable[int]) -> bool:
    """Una llegada sin ninguna unidad no es una llegada: algún producto tiene que haber llegado."""
    return all(r <= 0 for r in recibidas)


def estado_tras_llegada(lineas: Iterable[LineaLlegada]) -> str:
    """`recibida` si llegó todo y todo pasó la revisión; si faltó o se rechazó algo,
    `recibida_con_novedades`. En los dos casos la compra queda cerrada."""
    con_novedades = any(
        unidades_faltantes(linea.comprada, linea.recibida) > 0
        or unidades_rechazadas(linea.recibida, linea.aprobada) > 0
        for linea in lineas
    )
    return ESTADO_CON_NOVEDADES if con_novedades else ESTADO_RECIBIDA
