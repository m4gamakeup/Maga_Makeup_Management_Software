"""HU12 · Envío del estado de cuenta por WhatsApp, y Configuración de la Cloud API (ADR 0002)."""

import re
from datetime import date, datetime
from typing import Any, Literal

from pydantic import BaseModel, ValidationInfo, field_validator

from backend.schemas.pedidos import ClienteResumen
from backend.schemas.validacion import error

TipoEnvio = Literal["quincenal", "individual"]
EstadoEntrega = Literal["sent", "delivered", "read", "failed"]


class EnvioSalida(BaseModel):
    """Un envío del historial. `simulado`: modo de prueba, al cliente no le llegó nada."""

    id: int
    cliente: ClienteResumen
    fecha: datetime
    saldo_enviado: int
    tipo: TipoEnvio
    estado_entrega: EstadoEntrega
    simulado: bool
    error: str | None


class UltimoEnvio(BaseModel):
    """HU12 E3: la fecha del último estado de cuenta enviado al cliente (no cuenta los fallidos)."""

    fecha: datetime
    estado_entrega: EstadoEntrega
    simulado: bool


class ClienteOmitido(BaseModel):
    """Cliente con saldo al que no se le envía: no acepta WhatsApp o ya lo recibió esta quincena."""

    cliente: ClienteResumen
    saldo: int
    motivo: Literal["no_acepta_whatsapp", "ya_enviado"]


class ResultadoQuincena(BaseModel):
    """HU12 E1: qué pasó con cada cliente con saldo al hacer el envío de la quincena."""

    modo_prueba: bool
    enviados: list[EnvioSalida]
    fallidos: list[EnvioSalida]
    omitidos: list[ClienteOmitido]


class ResumenEnvios(BaseModel):
    """Sección Envíos WhatsApp: la quincena actual, a quién le llegaría y el historial."""

    modo_prueba: bool
    dia_de_cobro: date
    envio_quincenal_pendiente: bool
    ultimo_envio_quincenal: datetime | None
    por_enviar: int  # clientes con saldo que aceptan WhatsApp y aún no lo reciben esta quincena
    no_aceptan: list[ClienteOmitido]
    envios: list[EnvioSalida]


OrigenDato = Literal["app", "entorno", ""]
Proveedor = Literal["cloud_api", "ultramsg"]


class EstadoWhatsApp(BaseModel):
    """Configuración (solo Administrador): datos de la conexión. Los secretos nunca se muestran:
    solo si están configurados, de dónde salen y los últimos 4 caracteres del token."""

    configurado: bool
    modo_prueba: bool
    modo_prueba_guardado: bool  # el interruptor de Configuración
    modo_prueba_entorno: bool  # WHATSAPP_TEST_MODE: lo fuerza y no se puede apagar en la app
    phone_number_id: str
    business_account_id: str
    app_id: str
    api_version: str
    webhook_ruta: str
    token_configurado: bool
    token_final: str
    app_secret_configurado: bool
    verify_token_configurado: bool
    origen: dict[str, OrigenDato]
    actualizado_en: datetime | None
    envios_fallidos_15_dias: int
    ultimo_evento_webhook: datetime | None
    # Proveedor vigente (decisión de Sergio, 16 dic 2026): la Cloud API o UltraMsg.
    proveedor: Proveedor = "cloud_api"
    proveedor_origen: OrigenDato = ""
    ultramsg_instance_id: str = ""
    ultramsg_token_configurado: bool = False
    ultramsg_token_final: str = ""


class ConfigWhatsAppNueva(BaseModel):
    """Lo que escribe el Administrador. Los secretos en blanco conservan el valor guardado."""

    phone_number_id: str = ""
    business_account_id: str = ""
    app_id: str = ""
    api_version: str = ""
    access_token: str = ""
    app_secret: str = ""
    verify_token: str = ""
    modo_prueba: bool = False
    # None conserva lo guardado (clientes viejos de la API que no envían estos campos).
    proveedor: Proveedor | None = None
    ultramsg_instance_id: str | None = None
    ultramsg_token: str = ""

    @field_validator("ultramsg_instance_id", mode="before")
    @classmethod
    def check_instancia(cls, valor: Any) -> str | None:
        if valor is None:
            return None
        texto = str(valor).strip()
        if texto and not re.fullmatch(r"(instance)?\d+", texto):
            raise error("ultramsg_instance_id", "Escribe el ID de la instancia como instance12345.")
        return texto

    @field_validator("phone_number_id", "business_account_id", "app_id", mode="before")
    @classmethod
    def check_id(cls, valor: Any, info: ValidationInfo) -> str:
        texto = (valor or "").strip() if isinstance(valor, str | None) else str(valor)
        if texto and not texto.isdigit():
            raise error(info.field_name or "", "Escribe solo los números del ID que da Meta.")
        return texto

    @field_validator("api_version", mode="before")
    @classmethod
    def check_version(cls, valor: Any) -> str:
        texto = (valor or "").strip()
        if texto and not re.fullmatch(r"v\d+\.\d+", texto):
            raise error("api_version", "Escribe la versión como v26.0.")
        return texto

    @field_validator("access_token", "app_secret", "verify_token", "ultramsg_token", mode="before")
    @classmethod
    def check_secreto(cls, valor: Any, info: ValidationInfo) -> str:
        texto = (valor or "").strip()
        if any(c.isspace() for c in texto):
            raise error(
                info.field_name or "", "No debe tener espacios. Cópialo de nuevo desde Meta."
            )
        return texto


class PruebaConexion(BaseModel):
    numero: str


class VariablePlantilla(BaseModel):
    numero: int
    dato: str
    ejemplo: str


class PlantillaSalida(BaseModel):
    nombre: str
    cuando: str
    categoria: str
    idioma: str
    encabezado_documento: bool
    cuerpo: str
    pie: str
    variables: list[VariablePlantilla]
    vista_previa: str
