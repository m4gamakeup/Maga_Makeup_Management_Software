"""HU12 · Envío del estado de cuenta por WhatsApp, y Configuración de la Cloud API (ADR 0002)."""

from datetime import date, datetime
from typing import Literal

from pydantic import BaseModel

from backend.schemas.pedidos import ClienteResumen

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


class EstadoWhatsApp(BaseModel):
    """Configuración (solo Administrador): datos de la conexión. Los secretos nunca se muestran,
    solo si están configurados."""

    configurado: bool
    modo_prueba: bool
    phone_number_id: str
    business_account_id: str
    api_version: str
    webhook_ruta: str
    token_configurado: bool
    app_secret_configurado: bool
    verify_token_configurado: bool
    envios_fallidos_15_dias: int
    ultimo_evento_webhook: datetime | None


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
