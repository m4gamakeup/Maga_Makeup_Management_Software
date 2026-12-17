from datetime import datetime

from sqlalchemy import Boolean, DateTime, ForeignKey, String, func
from sqlalchemy.orm import Mapped, mapped_column

from backend.db import Base, IntId


class ConfigWhatsApp(Base):
    """Tabla `config_whatsapp` (migración 20261215070000_hu12_config_whatsapp.sql): una sola fila
    con la conexión a Meta que registra el Administrador. Los `*_cifrado` van con Fernet."""

    __tablename__ = "config_whatsapp"

    id: Mapped[int] = mapped_column(IntId, primary_key=True)
    phone_number_id: Mapped[str | None] = mapped_column(String)
    business_account_id: Mapped[str | None] = mapped_column(String)
    app_id: Mapped[str | None] = mapped_column(String)
    api_version: Mapped[str | None] = mapped_column(String)
    access_token_cifrado: Mapped[str | None] = mapped_column(String)
    access_token_final: Mapped[str | None] = mapped_column(String)  # últimos 4, para reconocerlo
    app_secret_cifrado: Mapped[str | None] = mapped_column(String)
    verify_token_cifrado: Mapped[str | None] = mapped_column(String)
    modo_prueba: Mapped[bool] = mapped_column(Boolean, default=False)
    # Migración 20261217030000_whatsapp_ultramsg.sql: proveedor alterno (null = el del entorno).
    proveedor: Mapped[str | None] = mapped_column(String)
    ultramsg_instance_id: Mapped[str | None] = mapped_column(String)
    ultramsg_token_cifrado: Mapped[str | None] = mapped_column(String)
    ultramsg_token_final: Mapped[str | None] = mapped_column(String)
    actualizado_por: Mapped[int | None] = mapped_column(IntId, ForeignKey("users.id"))
    actualizado_en: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
