"""Proveedores (HU06): registrar y editar un proveedor con los productos que ofrece, listar y ver
el detalle. Los productos que ofrece son filas de `producto_proveedores` (la misma tabla de la
sección Inventario), así que el precio de referencia de cada producto se recalcula aquí."""

from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from backend.modelos import Producto, ProductoProveedor, Proveedor
from backend.reglas.producto import precio_compra_de_referencia
from backend.reglas.proveedor import productos_que_quedarian_sin_precio
from backend.schemas.proveedores import (
    ProductoOfrecidoSalida,
    ProveedorDetalle,
    ProveedorEnLista,
    ProveedorNuevo,
)
from backend.servicios.errores import Conflicto, ErrorCampo, NoEncontrado

PROVEEDOR_NO_EXISTE = "El proveedor no existe."
PRODUCTO_NO_EXISTE = "Uno de los productos ya no existe. Recarga la lista y vuelve a elegirlo."
UNICO_PRECIO = (
    "No se puede quitar {nombre}: este proveedor es su único precio de compra. "
    "Agrégale otro proveedor en Inventario antes de quitarlo."
)


def telefono_duplicado(nombre: str) -> str:
    return f"Ya hay un proveedor registrado con ese teléfono: {nombre}"


def _por_telefono(session: Session, telefono: str) -> Proveedor | None:
    return session.scalar(select(Proveedor).where(Proveedor.telefono == telefono))


def _conflicto(otro: Proveedor) -> Conflicto:
    return Conflicto("telefono", telefono_duplicado(otro.nombre), existente_id=otro.id)


def _revisar_telefono(session: Session, telefono: str, excepto: int | None = None) -> None:
    otro = _por_telefono(session, telefono)
    if otro is not None and otro.id != excepto:
        raise _conflicto(otro)


def _productos(session: Session, datos: ProveedorNuevo) -> dict[int, Producto]:
    """Los productos elegidos, bloqueados hasta el commit (cambia su precio de referencia)."""
    ids = [p.producto_id for p in datos.productos]
    if not ids:
        return {}
    consulta = select(Producto).where(Producto.id.in_(ids)).with_for_update()
    encontrados = {p.id: p for p in session.scalars(consulta).unique()}
    if len(encontrados) != len(set(ids)):
        raise ErrorCampo("productos", PRODUCTO_NO_EXISTE)
    return encontrados


def _guardar(session: Session, proveedor: Proveedor) -> Proveedor:
    try:
        session.commit()
    except IntegrityError as causa:  # Otro registro tomó ese teléfono al mismo tiempo.
        session.rollback()
        otro = _por_telefono(session, proveedor.telefono)
        if otro is None:
            raise
        raise _conflicto(otro) from causa
    return proveedor


def _actualizar_referencia(producto: Producto) -> None:
    producto.precio_compra = precio_compra_de_referencia(
        p.precio_compra for p in producto.proveedores
    )


def crear_proveedor(session: Session, datos: ProveedorNuevo) -> Proveedor:
    """E1: guarda el proveedor y, en la misma transacción, los productos que ofrece con su precio.
    E2: si el teléfono ya es de otro proveedor, 409 con el proveedor existente."""
    _revisar_telefono(session, datos.telefono)
    productos = _productos(session, datos)
    proveedor = Proveedor(nombre=datos.nombre, telefono=datos.telefono)
    session.add(proveedor)
    session.flush()  # la base de datos le da su id
    for ofrecido in datos.productos:
        producto = productos[ofrecido.producto_id]
        producto.proveedores.append(
            ProductoProveedor(proveedor_id=proveedor.id, precio_compra=ofrecido.precio_compra)
        )
        _actualizar_referencia(producto)
    return _guardar(session, proveedor)


def obtener(session: Session, proveedor_id: int) -> Proveedor:
    proveedor = session.get(Proveedor, proveedor_id)
    if proveedor is None:
        raise NoEncontrado(PROVEEDOR_NO_EXISTE)
    return proveedor


def editar_proveedor(session: Session, proveedor_id: int, datos: ProveedorNuevo) -> Proveedor:
    """Cambia nombre, teléfono y productos que ofrece: actualiza el precio de los que siguen,
    agrega los nuevos y quita los demás (si no es el único precio del producto)."""
    proveedor = obtener(session, proveedor_id)
    _revisar_telefono(session, datos.telefono, excepto=proveedor.id)
    filas_actuales = list(
        session.scalars(
            select(ProductoProveedor).where(ProductoProveedor.proveedor_id == proveedor.id)
        )
    )
    actuales = {f.producto_id: f for f in filas_actuales}
    pedidos = {p.producto_id: p.precio_compra for p in datos.productos}
    quitados = [pid for pid in actuales if pid not in pedidos]
    if quitados:
        conteo = dict(
            session.execute(
                select(ProductoProveedor.producto_id, func.count())
                .where(ProductoProveedor.producto_id.in_(quitados))
                .group_by(ProductoProveedor.producto_id)
            ).all()
        )
        sin_precio = productos_que_quedarian_sin_precio(quitados, conteo)
        if sin_precio:
            producto = session.get(Producto, sin_precio[0])
            nombre = producto.nombre if producto else "ese producto"
            raise ErrorCampo("productos", UNICO_PRECIO.format(nombre=nombre))

    productos = _productos(session, datos)
    for pid in quitados:
        fila = actuales[pid]
        producto = session.get(Producto, pid)
        if producto is not None:
            producto.proveedores.remove(fila)
            _actualizar_referencia(producto)
    for pid, precio in pedidos.items():
        producto = productos[pid]
        fila = actuales.get(pid)
        if fila is None:
            producto.proveedores.append(
                ProductoProveedor(proveedor_id=proveedor.id, precio_compra=precio)
            )
        else:
            fila.precio_compra = precio
        _actualizar_referencia(producto)
    proveedor.nombre = datos.nombre
    proveedor.telefono = datos.telefono
    return _guardar(session, proveedor)


def listar(session: Session) -> list[ProveedorEnLista]:
    """Todos los proveedores por nombre, con cuántos productos ofrece cada uno."""
    conteo = (
        select(ProductoProveedor.proveedor_id, func.count().label("n"))
        .where(ProductoProveedor.proveedor_id.is_not(None))
        .group_by(ProductoProveedor.proveedor_id)
        .subquery()
    )
    consulta = (
        select(Proveedor, func.coalesce(conteo.c.n, 0))
        .outerjoin(conteo, conteo.c.proveedor_id == Proveedor.id)
        .order_by(func.lower(Proveedor.nombre), Proveedor.id)
    )
    return [
        ProveedorEnLista(id=p.id, nombre=p.nombre, telefono=p.telefono, productos=n)
        for p, n in session.execute(consulta).all()
    ]


def detalle(session: Session, proveedor: Proveedor) -> ProveedorDetalle:
    """El proveedor con los productos que ofrece, por nombre."""
    filas = session.execute(
        select(ProductoProveedor, Producto)
        .join(Producto, Producto.id == ProductoProveedor.producto_id)
        .where(ProductoProveedor.proveedor_id == proveedor.id)
        .order_by(func.lower(Producto.nombre), func.lower(Producto.marca))
    ).all()
    return ProveedorDetalle(
        id=proveedor.id,
        nombre=proveedor.nombre,
        telefono=proveedor.telefono,
        productos=[
            ProductoOfrecidoSalida(
                producto_id=producto.id,
                nombre=producto.nombre,
                marca=producto.marca,
                peso=producto.peso,
                precio_compra=fila.precio_compra,
                activo=producto.activo,
            )
            for fila, producto in filas
        ],
    )
