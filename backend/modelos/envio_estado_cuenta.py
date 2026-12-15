from datetime import datetime

from sqlalchemy import BigInteger, Boolean, DateTime, ForeignKey, String, func
from sqlalchemy.orm import Mapped, mapped_column

from backend.db import Base, IntId


class EnvioEstadoCuenta(Base):
    """Tabla `envios_estado_cuenta` (migración 20261215060000_hu12_envios_estado_cuenta.sql):
    cada estado de cuenta enviado (o intentado) por WhatsApp a un cliente (HU12)."""

    __tablename__ = "envios_estado_cuenta"

    id: Mapped[int] = mapped_column(IntId, primary_key=True)
    cliente_id: Mapped[int] = mapped_column(IntId, ForeignKey("clientes.id"))
    fecha: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    saldo_enviado: Mapped[int] = mapped_column(BigInteger)
    whatsapp_message_id: Mapped[str | None] = mapped_column(String)
    estado_entrega: Mapped[str] = mapped_column(String, default="sent")
    tipo: Mapped[str] = mapped_column(String, default="individual")
    simulado: Mapped[bool] = mapped_column(Boolean, default=False)
    error: Mapped[str | None] = mapped_column(String)
    enviado_por: Mapped[int | None] = mapped_column(IntId, ForeignKey("users.id"))
    actualizado_en: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
