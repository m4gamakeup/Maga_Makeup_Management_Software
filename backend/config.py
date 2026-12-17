"""Backend environment variables (see .env.example and docs/arquitectura.md)."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=(".env", ".env.local"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Postgres connection. On Vercel: session-mode pooler (*.pooler.supabase.com:5432).
    database_url: str = ""
    # Secret used to sign session tokens (ADR 0003). At least 32 random characters.
    session_secret: str = ""
    # Supabase Storage para las imágenes de productos (HU01). Solo en el backend.
    supabase_url: str = ""
    supabase_service_role_key: str = ""
    # Sin Supabase Storage, en local las imágenes se guardan en esta carpeta.
    imagenes_dir: str = ".local/imagenes"
    # WhatsApp Cloud API de Meta (ADR 0002, HU12). Vacíos en local y CI: sin token ni número el
    # envío queda en modo de prueba (se registra como simulado y al cliente no le llega nada).
    whatsapp_access_token: str = ""
    whatsapp_phone_number_id: str = ""
    whatsapp_business_account_id: str = ""
    # Solo para crear las plantillas (backend/scripts/create_whatsapp_templates.py).
    whatsapp_app_id: str = ""
    whatsapp_app_secret: str = ""
    whatsapp_verify_token: str = ""
    whatsapp_api_version: str = "v26.0"
    # Llave Fernet para cifrar en la base el token y los secretos que registra el Administrador.
    # Si falta, se deriva de SESSION_SECRET (cambiar SESSION_SECRET obliga a escribirlos de nuevo).
    whatsapp_encryption_key: str = ""
    # Con "true" nunca se llama a Meta aunque haya credenciales (pruebas en un despliegue real).
    whatsapp_test_mode: bool = False
    # Proveedor de WhatsApp: "cloud_api" (Meta, por defecto) o "ultramsg". Lo elegido en
    # Configuración tiene prioridad. UltraMsg (ultramsg.com) no usa plantillas de Meta.
    whatsapp_provider: str = ""
    ultramsg_instance_id: str = ""
    ultramsg_token: str = ""


@lru_cache
def get_settings() -> Settings:
    return Settings()
