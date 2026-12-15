from datetime import datetime

from sqlalchemy import BigInteger, DateTime, ForeignKey, String, func
from sqlalchemy.orm import Mapped, mapped_column

from backend.db import Base, IntId


class Pago(Base):
    """Tabla `pagos` (migración 20261215033000_hu04_pagos.sql): cuota inicial (HU04) y contado
    (HU09). Un pedido tiene a lo sumo un pago de cada tipo."""

    __tablename__ = "pagos"

    id: Mapped[int] = mapped_column(IntId, primary_key=True)
    pedido_id: Mapped[int] = mapped_column(IntId, ForeignKey("pedidos.id"))
    tipo: Mapped[str] = mapped_column(String)
    valor: Mapped[int] = mapped_column(BigInteger)
    fecha: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    medio: Mapped[str] = mapped_column(String)
    comprobante: Mapped[str | None] = mapped_column(String)
    registrado_por: Mapped[int | None] = mapped_column(IntId, ForeignKey("users.id"))
    creado_en: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
