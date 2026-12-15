"""Despacho y entrega del pedido (HU08).

`despachar` y `entregar` cambian el estado con el punto único de HU10 (`al_cambiar_estado`), así
que la deuda de un crédito menor a $100.000 nace al registrar la entrega, en la misma
transacción. Al despachar se descuentan las unidades del inventario con los productos bloqueados,
para que dos despachos al mismo tiempo no dejen la existencia negativa.
"""

from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.modelos import DetallePedido, Pedido, Producto, User
from backend.reglas.despacho import (
    DOMICILIO,
    ENTREGADO,
    ESTADOS_CON_ENTREGA_EDITABLE,
    LineaDespacho,
    condiciones_faltantes,
    costo_envio_del_pedido,
    envio_que_paga_el_cliente,
    estado_tras_despacho,
    listo_para_despachar,
    nombre_estado,
    pago_pendiente,
    productos_sin_existencia,
    se_puede_despachar,
    se_puede_entregar,
)
from backend.schemas.despacho import (
    CondicionFaltante,
    EntregaNueva,
    FaltanteSalida,
    VerificacionDespacho,
)
from backend.servicios.cartera import al_cambiar_estado, cargar_envio_a_deuda
from backend.servicios.errores import Conflicto, NoEncontrado

PEDIDO_NO_EXISTE = "El pedido no existe."


def obtener(session: Session, pedido_id: int, bloquear: bool = False) -> Pedido:
    consulta = select(Pedido).where(Pedido.id == pedido_id)
    if bloquear:
        consulta = consulta.with_for_update(of=Pedido)
    pedido = session.scalar(consulta)
    if pedido is None:
        raise NoEncontrado(PEDIDO_NO_EXISTE)
    return pedido


def _unidades(pedido: Pedido) -> int:
    return sum(linea.cantidad for linea in pedido.detalle)


def _lineas(pedido: Pedido, productos: dict[int, Producto] | None = None) -> list[LineaDespacho]:
    def producto(linea: DetallePedido) -> Producto:
        return productos[linea.producto_id] if productos else linea.producto

    return [
        LineaDespacho(
            producto_id=linea.producto_id,
            nombre=producto(linea).nombre,
            cantidad=linea.cantidad,
            existencia=producto(linea).existencia,
        )
        for linea in sorted(pedido.detalle, key=lambda d: d.producto.nombre.lower())
    ]


def pedido_listo_para_despachar(pedido: Pedido) -> bool:
    """Para la lista de pedidos y el Inicio de la Dueña (lee la existencia de hoy)."""
    return listo_para_despachar(
        pedido.estado,
        pedido.modalidad_pago,
        pedido.total,
        pedido.estado_pago,
        _lineas(pedido),
        pedido.modalidad_entrega,
        pedido.fecha_entrega_acordada,
        pedido.direccion_entrega,
        pedido.costo_envio,
    )


def verificar(pedido: Pedido) -> VerificacionDespacho:
    """La revisión del pedido antes de despacharlo (E1 a E5). Solo lee."""
    puede_salir = se_puede_despachar(pedido.estado)
    pago = pago_pendiente(pedido.modalidad_pago, pedido.total, pedido.estado, pedido.estado_pago)
    faltantes = productos_sin_existencia(_lineas(pedido)) if puede_salir else []
    condiciones = condiciones_faltantes(
        pedido.modalidad_entrega,
        pedido.fecha_entrega_acordada,
        pedido.direccion_entrega,
        costo_envio_del_pedido(pedido.modalidad_entrega, pedido.costo_envio),
    )
    if se_puede_entregar(pedido.estado):
        accion = "entregar"
    elif puede_salir and pedido.modalidad_entrega == DOMICILIO:
        accion = "despachar"
    elif puede_salir and pedido.modalidad_entrega:
        accion = "listo_para_recoger"
    else:
        accion = None
    listo = puede_salir and pago is None and not faltantes and not condiciones
    return VerificacionDespacho(
        pedido_id=pedido.id,
        estado=pedido.estado,
        modalidad_entrega=pedido.modalidad_entrega,  # type: ignore[arg-type]
        accion=accion,  # type: ignore[arg-type]
        puede_despachar=listo,
        pago_pendiente=pago if puede_salir else None,
        faltantes=[
            FaltanteSalida(
                producto_id=f.producto_id,
                nombre=f.nombre,
                cantidad=f.cantidad,
                existencia=f.existencia,
                faltan=f.faltan,
            )
            for f in faltantes
        ],
        condiciones_faltantes=[
            CondicionFaltante(campo=c, mensaje=m) for c, m in condiciones.items()
        ]
        if puede_salir
        else [],
        costo_envio=costo_envio_del_pedido(pedido.modalidad_entrega, pedido.costo_envio),
        envio_cliente=envio_que_paga_el_cliente(
            pedido.modalidad_entrega, pedido.costo_envio, _unidades(pedido)
        ),
        unidades=_unidades(pedido),
    )


def guardar_entrega(session: Session, pedido_id: int, datos: EntregaNueva) -> Pedido:
    """Completa las condiciones de entrega y el repartidor (E1, E2, E5). Solo antes de salir."""
    pedido = obtener(session, pedido_id, bloquear=True)
    if pedido.estado not in ESTADOS_CON_ENTREGA_EDITABLE:
        raise Conflicto(
            "estado",
            f"El pedido #{pedido.id} está «{nombre_estado(pedido.estado)}»: "
            "ya no se pueden cambiar sus condiciones de entrega.",
        )
    pedido.modalidad_entrega = datos.modalidad_entrega
    pedido.fecha_entrega_acordada = datos.fecha_entrega_acordada
    pedido.direccion_entrega = datos.direccion_entrega
    pedido.costo_envio = datos.costo_envio
    pedido.repartidor_nombre = datos.repartidor_nombre
    pedido.repartidor_telefono = datos.repartidor_telefono
    session.commit()
    session.refresh(pedido)
    return pedido


def despachar(session: Session, pedido_id: int, documento_usuario: str) -> Pedido:
    """Despacha (domicilio, E1) o deja listo para recoger (bodega, E2). Rechaza si falta el pago
    (E3), existencias (E4) o condiciones de entrega (E5). Descuenta el inventario."""
    pedido = obtener(session, pedido_id, bloquear=True)
    if not se_puede_despachar(pedido.estado):
        raise Conflicto(
            "estado",
            f"El pedido #{pedido.id} está «{nombre_estado(pedido.estado)}»: no se puede despachar.",
        )

    pago = pago_pendiente(pedido.modalidad_pago, pedido.total, pedido.estado, pedido.estado_pago)
    if pago:
        raise Conflicto("pago", pago)

    condiciones = condiciones_faltantes(
        pedido.modalidad_entrega,
        pedido.fecha_entrega_acordada,
        pedido.direccion_entrega,
        costo_envio_del_pedido(pedido.modalidad_entrega, pedido.costo_envio),
    )
    if condiciones:
        raise Conflicto(
            "entrega",
            "Completa las condiciones de entrega antes de continuar: "
            + " ".join(condiciones.values()),
        )

    # Existencias de este momento, con los productos bloqueados hasta el commit.
    ids = [linea.producto_id for linea in pedido.detalle]
    productos = {
        p.id: p
        for p in session.scalars(
            select(Producto).where(Producto.id.in_(ids)).with_for_update(of=Producto)
        ).unique()
    }
    faltantes = productos_sin_existencia(_lineas(pedido, productos))
    if faltantes:
        detalle = ", ".join(
            f"{f.nombre} (falta{'n' if f.faltan != 1 else ''} {f.faltan})" for f in faltantes
        )
        raise Conflicto("existencias", f"No hay existencias suficientes: {detalle}.")

    for linea in pedido.detalle:
        productos[linea.producto_id].existencia -= linea.cantidad

    pedido.costo_envio = costo_envio_del_pedido(pedido.modalidad_entrega, pedido.costo_envio)
    pedido.despachado_en = datetime.now(UTC)
    pedido.despachado_por = session.scalar(
        select(User.id).where(User.document == documento_usuario)
    )
    al_cambiar_estado(session, pedido, estado_tras_despacho(pedido.modalidad_entrega or ""))
    # Crédito desde $100.000: su deuda nació al pagar la cuota; el envío que le toca (RN03) se
    # le suma ahora que se conoce (HU10).
    cargar_envio_a_deuda(session, pedido)
    session.commit()
    session.refresh(pedido)
    return pedido


def entregar(session: Session, pedido_id: int) -> Pedido:
    """Registra la entrega o la recogida. En crédito menor a $100.000 nace la deuda (HU10)."""
    pedido = obtener(session, pedido_id, bloquear=True)
    if not se_puede_entregar(pedido.estado):
        raise Conflicto(
            "estado",
            f"El pedido #{pedido.id} está «{nombre_estado(pedido.estado)}»: se marca como "
            "entregado después de despacharlo o de dejarlo listo para recoger.",
        )
    pedido.entregado_en = datetime.now(UTC)
    al_cambiar_estado(session, pedido, ENTREGADO)
    session.commit()
    session.refresh(pedido)
    return pedido
