from datetime import datetime

from sqlalchemy import BigInteger, DateTime, ForeignKey, String, func
from sqlalchemy.orm import Mapped, mapped_column

from backend.db import Base, IntId


class Abono(Base):
    """Tabla `abonos` (migración 20261215022225_hu14_abonos.sql): un pago a una deuda (HU14)."""

    __tablename__ = "abonos"

    id: Mapped[int] = mapped_column(IntId, primary_key=True)
    deuda_id: Mapped[int] = mapped_column(IntId, ForeignKey("deudas.id"))
    valor: Mapped[int] = mapped_column(BigInteger)
    medio: Mapped[str] = mapped_column(String)
    comprobante: Mapped[str | None] = mapped_column(String)
    registrado_por: Mapped[int | None] = mapped_column(IntId, ForeignKey("users.id"))
    registrado_en: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
