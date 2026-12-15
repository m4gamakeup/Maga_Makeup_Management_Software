"""Compras al proveedor y llegada de productos a la bodega (HU07).

La Dueña registra la compra (queda por recibir) y, cuando llega, cuántas unidades llegaron de cada
producto y cuántas pasan la revisión de calidad. En una sola transacción: las aprobadas suben a la
existencia, el precio de ese proveedor se actualiza si cambió y la compra se cierra.
"""

from collections.abc import Iterable
from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.modelos import Compra, DetalleCompra, Producto, ProductoProveedor, Proveedor, User
from backend.reglas.compras import (
    ESTADO_POR_RECIBIR,
    LLEGADA_VACIA,
    PRODUCTO_REPETIDO,
    LineaLlegada,
    error_en_linea_de_llegada,
    estado_tras_llegada,
    llegada_vacia,
    primer_repetido,
    total_compra,
    unidades_faltantes,
    unidades_que_suben,
    unidades_rechazadas,
)
from backend.reglas.producto import precio_compra_de_referencia
from backend.schemas.compras import (
    CompraNueva,
    CompraSalida,
    EstadoCompra,
    LineaCompraSalida,
    LlegadaNueva,
)
from backend.schemas.productos import ProveedorSalida
from backend.servicios.errores import Conflicto, ErrorCampo, NoEncontrado
from backend.servicios.productos import PRODUCTO_NO_EXISTE, PROVEEDOR_NO_EXISTE
from backend.servicios.productos import a_salida as producto_a_salida

LIMITE_COMPRAS = 200
COMPRA_NO_EXISTE = "La compra no existe."
COMPRA_YA_RECIBIDA = (
    "Esta compra ya se recibió. Si llegaron más productos, regístralos en otra compra."
)
PRODUCTO_INACTIVO = "Este producto está desactivado. Reactívalo en Inventario para comprarlo."
PRODUCTO_FUERA_DE_LA_COMPRA = "Este producto no está en la compra."
FALTA_PRODUCTO = "Falta registrar cuántas unidades llegaron de {nombre}."


# --- Salida --------------------------------------------------------------------------------


def _nombres(session: Session, compras: Iterable[Compra]) -> dict[int, str]:
    """Nombre de quien registró y de quien recibió cada compra."""
    ids = {i for c in compras for i in (c.registrada_por, c.recibida_por) if i is not None}
    if not ids:
        return {}
    filas = session.execute(select(User.id, User.name).where(User.id.in_(ids))).all()
    return {usuario_id: nombre for usuario_id, nombre in filas}


def _linea(detalle: DetalleCompra) -> LineaCompraSalida:
    comprada = detalle.cantidad_comprada
    recibida, aprobada = detalle.cantidad_recibida, detalle.cantidad_aprobada
    llego = recibida is not None and aprobada is not None
    return LineaCompraSalida(
        producto_id=detalle.producto_id,
        nombre=detalle.producto.nombre,
        marca=detalle.producto.marca,
        peso=detalle.producto.peso,
        imagen_url=producto_a_salida(detalle.producto).imagen_url,
        cantidad_comprada=comprada,
        precio_compra=detalle.precio_compra,
        subtotal=total_compra([(comprada, detalle.precio_compra)]),
        cantidad_recibida=recibida,
        cantidad_aprobada=aprobada,
        cantidad_rechazada=unidades_rechazadas(recibida, aprobada) if llego else None,
        cantidad_faltante=unidades_faltantes(comprada, recibida) if llego else None,
        observaciones=detalle.observaciones,
    )


def a_salida(compra: Compra, nombres: dict[int, str]) -> CompraSalida:
    lineas = [_linea(d) for d in compra.lineas]
    recibida = compra.estado != ESTADO_POR_RECIBIR

    def suma(campo: str) -> int | None:
        return sum(getattr(linea, campo) or 0 for linea in lineas) if recibida else None

    return CompraSalida(
        id=compra.id,
        proveedor=ProveedorSalida.model_validate(compra.proveedor),
        pedido_id=compra.pedido_id,
        estado=compra.estado,
        creada_en=compra.creada_en,
        registrada_por=nombres.get(compra.registrada_por) if compra.registrada_por else None,
        recibida_en=compra.recibida_en,
        recibida_por=nombres.get(compra.recibida_por) if compra.recibida_por else None,
        total=total_compra((d.cantidad_comprada, d.precio_compra) for d in compra.lineas),
        unidades_compradas=sum(d.cantidad_comprada for d in compra.lineas),
        unidades_aprobadas=suma("cantidad_aprobada"),
        unidades_rechazadas=suma("cantidad_rechazada"),
        unidades_faltantes=suma("cantidad_faltante"),
        lineas=lineas,
    )


def salida(session: Session, compra: Compra) -> CompraSalida:
    return a_salida(compra, _nombres(session, [compra]))


# --- Consultas -----------------------------------------------------------------------------


def listar_compras(session: Session, estado: EstadoCompra | None = None) -> list[CompraSalida]:
    """Las compras más recientes primero; con `estado`, solo las de ese estado."""
    consulta = select(Compra).order_by(Compra.creada_en.desc(), Compra.id.desc())
    if estado is not None:
        consulta = consulta.where(Compra.estado == estado)
    compras = list(session.scalars(consulta.limit(LIMITE_COMPRAS)).unique())
    nombres = _nombres(session, compras)
    return [a_salida(c, nombres) for c in compras]


def obtener_compra(session: Session, compra_id: int, bloquear: bool = False) -> Compra:
    """La compra o 404. `bloquear` la reserva hasta el commit: dos personas no pueden registrar a
    la vez la llegada de la misma compra."""
    consulta = select(Compra).where(Compra.id == compra_id)
    if bloquear:
        consulta = consulta.with_for_update(of=Compra)
    compra = session.scalars(consulta).unique().one_or_none()
    if compra is None:
        raise NoEncontrado(COMPRA_NO_EXISTE)
    return compra


# --- Registrar la compra -------------------------------------------------------------------


def registrar_compra(session: Session, datos: CompraNueva, usuario_id: int) -> Compra:
    """La compra queda por recibir. No cambia la existencia: eso pasa con la llegada."""
    if session.get(Proveedor, datos.proveedor_id) is None:
        raise ErrorCampo("proveedor_id", PROVEEDOR_NO_EXISTE)

    ids = [linea.producto_id for linea in datos.lineas]
    repetido = primer_repetido(ids)
    if repetido is not None:
        raise ErrorCampo("producto_id", PRODUCTO_REPETIDO, ruta=("lineas", repetido))

    productos = {
        p.id: p for p in session.scalars(select(Producto).where(Producto.id.in_(ids))).unique()
    }
    for posicion, linea in enumerate(datos.lineas):
        producto = productos.get(linea.producto_id)
        if producto is None:
            raise ErrorCampo("producto_id", PRODUCTO_NO_EXISTE, ruta=("lineas", posicion))
        if not producto.activo:
            raise ErrorCampo("producto_id", PRODUCTO_INACTIVO, ruta=("lineas", posicion))

    compra = Compra(
        proveedor_id=datos.proveedor_id,
        estado=ESTADO_POR_RECIBIR,
        registrada_por=usuario_id,
        lineas=[
            DetalleCompra(
                producto_id=linea.producto_id,
                cantidad_comprada=linea.cantidad_comprada,
                precio_compra=linea.precio_compra,
            )
            for linea in datos.lineas
        ],
    )
    session.add(compra)
    session.commit()
    session.refresh(compra)
    return compra


# --- Registrar la llegada ------------------------------------------------------------------


def _actualizar_precio(producto: Producto, proveedor_id: int, precio: int) -> None:
    """Si la compra llegó a otro precio, se actualiza el de ese proveedor (o se agrega si el
    producto aún no lo tenía) y, con él, el precio de referencia (el más alto)."""
    fila = next((p for p in producto.proveedores if p.proveedor_id == proveedor_id), None)
    if fila is None:
        producto.proveedores.append(
            ProductoProveedor(proveedor_id=proveedor_id, precio_compra=precio)
        )
    else:
        fila.precio_compra = precio
    producto.precio_compra = precio_compra_de_referencia(
        p.precio_compra for p in producto.proveedores
    )


def registrar_llegada(
    session: Session, compra_id: int, datos: LlegadaNueva, usuario_id: int
) -> Compra:
    """E1–E5 de HU07, en una transacción. 409 si la compra ya se recibió."""
    compra = obtener_compra(session, compra_id, bloquear=True)
    if compra.estado != ESTADO_POR_RECIBIR:
        raise Conflicto("compra", COMPRA_YA_RECIBIDA)

    por_producto = {d.producto_id: d for d in compra.lineas}
    ids = [linea.producto_id for linea in datos.lineas]
    repetido = primer_repetido(ids)
    if repetido is not None:
        raise ErrorCampo("producto_id", PRODUCTO_REPETIDO, ruta=("lineas", repetido))
    for posicion, linea in enumerate(datos.lineas):
        if linea.producto_id not in por_producto:
            raise ErrorCampo("producto_id", PRODUCTO_FUERA_DE_LA_COMPRA, ruta=("lineas", posicion))
    faltan = [d for d in compra.lineas if d.producto_id not in set(ids)]
    if faltan:
        raise ErrorCampo("lineas", FALTA_PRODUCTO.format(nombre=faltan[0].producto.nombre))

    for posicion, linea in enumerate(datos.lineas):
        problema = error_en_linea_de_llegada(
            por_producto[linea.producto_id].cantidad_comprada,
            linea.cantidad_recibida,
            linea.cantidad_aprobada,
            linea.observaciones,
        )
        if problema:
            raise ErrorCampo(*problema, ruta=("lineas", posicion))
    if llegada_vacia(linea.cantidad_recibida for linea in datos.lineas):
        raise ErrorCampo("lineas", LLEGADA_VACIA)

    # Se reservan los productos (en orden, para que dos llegadas no se esperen entre sí al revés)
    # y se leen de nuevo: la existencia a la que se suma es la de este momento.
    productos = {
        p.id: p
        for p in session.scalars(
            select(Producto)
            .where(Producto.id.in_(ids))
            .order_by(Producto.id)
            .with_for_update(of=Producto)
            .execution_options(populate_existing=True)
        ).unique()
    }
    for linea in datos.lineas:
        detalle = por_producto[linea.producto_id]
        detalle.cantidad_recibida = linea.cantidad_recibida
        detalle.cantidad_aprobada = linea.cantidad_aprobada
        detalle.observaciones = linea.observaciones
        producto = productos[linea.producto_id]
        producto.existencia += unidades_que_suben(linea.cantidad_aprobada)
        if linea.cantidad_recibida > 0:
            _actualizar_precio(producto, compra.proveedor_id, detalle.precio_compra)

    compra.estado = estado_tras_llegada(
        LineaLlegada(
            comprada=d.cantidad_comprada,
            recibida=d.cantidad_recibida or 0,
            aprobada=d.cantidad_aprobada or 0,
        )
        for d in compra.lineas
    )
    compra.recibida_en = datetime.now(UTC)
    compra.recibida_por = usuario_id
    session.commit()
    session.refresh(compra)
    return compra
