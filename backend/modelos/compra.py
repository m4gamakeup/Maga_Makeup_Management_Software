from datetime import datetime

from sqlalchemy import BigInteger, DateTime, ForeignKey, Integer, String, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.db import Base, IntId
from backend.modelos.producto import Producto
from backend.modelos.proveedor import Proveedor


class Compra(Base):
    """Tabla `compras` (migración 20261213045339_hu07_compras.sql): compra al proveedor.

    `por_recibir` hasta que se registra su llegada (HU07); luego `recibida` o
    `recibida_con_novedades`. `pedido_id` lo llenará HU05.
    """

    __tablename__ = "compras"

    id: Mapped[int] = mapped_column(IntId, primary_key=True)
    proveedor_id: Mapped[int] = mapped_column(IntId, ForeignKey("proveedores.id"))
    pedido_id: Mapped[int | None] = mapped_column(IntId, ForeignKey("pedidos.id"))
    estado: Mapped[str] = mapped_column(String, default="por_recibir")
    registrada_por: Mapped[int | None] = mapped_column(IntId, ForeignKey("users.id"))
    creada_en: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    recibida_por: Mapped[int | None] = mapped_column(IntId, ForeignKey("users.id"))
    recibida_en: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    proveedor: Mapped[Proveedor] = relationship(lazy="joined", innerjoin=True)
    lineas: Mapped[list["DetalleCompra"]] = relationship(
        back_populates="compra",
        lazy="selectin",
        cascade="all, delete-orphan",
        order_by="DetalleCompra.id",
    )


class DetalleCompra(Base):
    """Tabla `detalle_compra`: un producto de la compra. Lo recibido y aprobado es null hasta la
    llegada. Faltantes = comprada − recibida; rechazadas = recibida − aprobada."""

    __tablename__ = "detalle_compra"
    __table_args__ = (UniqueConstraint("compra_id", "producto_id"),)

    id: Mapped[int] = mapped_column(IntId, primary_key=True)
    compra_id: Mapped[int] = mapped_column(IntId, ForeignKey("compras.id", ondelete="CASCADE"))
    producto_id: Mapped[int] = mapped_column(IntId, ForeignKey("productos.id"))
    cantidad_comprada: Mapped[int] = mapped_column(Integer)
    precio_compra: Mapped[int] = mapped_column(BigInteger)
    cantidad_recibida: Mapped[int | None] = mapped_column(Integer)
    cantidad_aprobada: Mapped[int | None] = mapped_column(Integer)
    observaciones: Mapped[str | None] = mapped_column(String)

    compra: Mapped[Compra] = relationship(back_populates="lineas")
    producto: Mapped[Producto] = relationship(lazy="joined")
