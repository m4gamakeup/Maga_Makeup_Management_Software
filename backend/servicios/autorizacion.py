"""Autorización automática de la compra al proveedor (HU05).

`autorizar_si_corresponde` no hace commit: la llaman `crear_pedido` (E1, al guardar el pedido) y
`al_cambiar_estado` (E2, al pasar a Cuota Inicial Abonada) dentro de su propia transacción, para
que el cambio de estado y las compras queden juntos o no quede ninguno.
"""

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.modelos import Compra, DetalleCompra, Pedido, ProductoProveedor
from backend.reglas.autorizacion import (
    ESTADO_AUTORIZADO,
    Faltante,
    PrecioProveedor,
    agrupar_por_proveedor,
    aviso_sin_proveedor,
    puede_autorizar,
)
from backend.reglas.compras import ESTADO_POR_RECIBIR


def autorizar_si_corresponde(
    session: Session, pedido: Pedido, usuario_id: int | None = None
) -> list[Compra]:
    """Si el pedido cumple la política (E1, E2), lo pasa a Autorizado y crea una compra Por
    recibir por proveedor con las unidades que faltaban (HU02). Devuelve las compras creadas."""
    if not puede_autorizar(
        pedido.modalidad_pago, pedido.total, pedido.estado, pedido.requiere_compra
    ):
        return []

    ids = [linea.producto_id for linea in pedido.detalle if (linea.faltantes or 0) > 0]
    precios: dict[int, list[PrecioProveedor]] = {i: [] for i in ids}
    for fila in session.scalars(
        select(ProductoProveedor).where(ProductoProveedor.producto_id.in_(ids))
    ):
        precios[fila.producto_id].append(PrecioProveedor(fila.proveedor_id, fila.precio_compra))

    por_proveedor, _ = agrupar_por_proveedor(
        Faltante(
            producto_id=linea.producto_id,
            nombre=linea.producto.nombre,
            unidades=linea.faltantes or 0,
            precios=tuple(precios.get(linea.producto_id, [])),
        )
        for linea in sorted(pedido.detalle, key=lambda d: d.producto_id)
    )

    compras = [
        Compra(
            proveedor_id=proveedor_id,
            pedido_id=pedido.id,
            estado=ESTADO_POR_RECIBIR,
            registrada_por=usuario_id,
            lineas=[
                DetalleCompra(
                    producto_id=linea.producto_id,
                    cantidad_comprada=linea.unidades,
                    precio_compra=linea.precio_compra,
                )
                for linea in lineas
            ],
        )
        for proveedor_id, lineas in sorted(por_proveedor.items())
    ]
    session.add_all(compras)
    pedido.estado = ESTADO_AUTORIZADO
    session.flush()
    return compras


def avisos_sin_proveedor(session: Session, pedidos: list[Pedido]) -> dict[int, str]:
    """Para la lista de pedidos y el Inicio: los pedidos autorizados con faltantes a los que no
    se les pudo crear compra porque el producto no tiene proveedor. Una sola consulta."""
    autorizados = [p for p in pedidos if p.estado == ESTADO_AUTORIZADO and p.requiere_compra]
    if not autorizados:
        return {}
    comprados: dict[int, set[int]] = {p.id: set() for p in autorizados}
    filas = session.execute(
        select(Compra.pedido_id, DetalleCompra.producto_id)
        .join(DetalleCompra, DetalleCompra.compra_id == Compra.id)
        .where(Compra.pedido_id.in_(comprados.keys()))
    )
    for pedido_id, producto_id in filas:
        comprados[pedido_id].add(producto_id)
    avisos: dict[int, str] = {}
    for pedido in autorizados:
        sin = [
            linea.producto.nombre
            for linea in sorted(pedido.detalle, key=lambda d: d.producto.nombre.lower())
            if (linea.faltantes or 0) > 0 and linea.producto_id not in comprados[pedido.id]
        ]
        aviso = aviso_sin_proveedor(sin)
        if aviso:
            avisos[pedido.id] = aviso
    return avisos
