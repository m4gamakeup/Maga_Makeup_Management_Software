"""Reglas de la autorización automática de la compra al proveedor (HU05, RN01).

- E1: un pedido que no pide cuota inicial (contado, o crédito menor a $100.000) y requiere compra
  (HU02) se autoriza al guardarlo.
- E2: un crédito desde $100.000 que requiere compra se autoriza cuando pasa a *Cuota Inicial
  Abonada*.
- E3: mientras espera la cuota, no se autoriza y se avisa por qué.

Al autorizar se le compra a cada producto faltante a su proveedor **más barato** (decisión de
Magdiel, 14 dic 2026): una compra *Por recibir* por proveedor (tablas de HU07).
"""

from collections.abc import Iterable
from dataclasses import dataclass

from backend.reglas.pedido import requiere_cuota_inicial

ESTADO_AUTORIZADO = "autorizado"
ESTADO_REGISTRADO = "registrado"
ESTADO_CUOTA_ABONADA = "cuota_inicial_abonada"
ESTADOS_ESPERANDO_CUOTA = frozenset({"cuota_inicial_por_fijar", "esperando_cuota_inicial"})

AVISO_ESPERANDO_CUOTA = "La compra se autorizará cuando se abone la cuota inicial."
AVISO_SIN_PROVEEDOR = (
    "Compra autorizada, pero {productos} no tiene proveedor: regístrala a mano en Compras."
)


def puede_autorizar(modalidad_pago: str, total: int, estado: str, requiere_compra: bool) -> bool:
    """E1 y E2: el pedido requiere compra y ya no espera la cuota inicial."""
    if not requiere_compra:
        return False
    if requiere_cuota_inicial(modalidad_pago, total):
        return estado == ESTADO_CUOTA_ABONADA
    return estado == ESTADO_REGISTRADO


def aviso_autorizacion(estado: str, requiere_compra: bool) -> str | None:
    """E3: qué ve la Dueña en un pedido que requiere compra y aún espera la cuota inicial."""
    if requiere_compra and estado in ESTADOS_ESPERANDO_CUOTA:
        return AVISO_ESPERANDO_CUOTA
    return None


@dataclass(frozen=True)
class PrecioProveedor:
    proveedor_id: int | None  # None: precio "sin proveedor" (no sirve para comprar)
    precio_compra: int


def proveedor_mas_barato(precios: Iterable[PrecioProveedor]) -> PrecioProveedor | None:
    """El proveedor con el menor precio de compra. Un precio sin proveedor no cuenta (no hay a
    quién comprarle). Empate: el de menor id, para que siempre dé lo mismo."""
    con_proveedor = [p for p in precios if p.proveedor_id is not None]
    if not con_proveedor:
        return None
    return min(con_proveedor, key=lambda p: (p.precio_compra, p.proveedor_id))


@dataclass(frozen=True)
class Faltante:
    producto_id: int
    nombre: str
    unidades: int
    precios: tuple[PrecioProveedor, ...]


@dataclass(frozen=True)
class LineaCompra:
    producto_id: int
    unidades: int
    precio_compra: int


def agrupar_por_proveedor(
    faltantes: Iterable[Faltante],
) -> tuple[dict[int, list[LineaCompra]], list[str]]:
    """Las compras por proveedor (al más barato de cada producto) y los productos sin a quién
    comprarle (por nombre)."""
    compras: dict[int, list[LineaCompra]] = {}
    sin_proveedor: list[str] = []
    for faltante in faltantes:
        if faltante.unidades <= 0:
            continue
        mejor = proveedor_mas_barato(faltante.precios)
        if mejor is None:
            sin_proveedor.append(faltante.nombre)
            continue
        compras.setdefault(mejor.proveedor_id, []).append(  # type: ignore[arg-type]
            LineaCompra(faltante.producto_id, faltante.unidades, mejor.precio_compra)
        )
    return compras, sin_proveedor


def aviso_sin_proveedor(productos: list[str]) -> str | None:
    if not productos:
        return None
    if len(productos) == 1:
        texto = productos[0]
    else:
        texto = ", ".join(productos[:-1]) + " y " + productos[-1]
    return AVISO_SIN_PROVEEDOR.format(productos=texto)
