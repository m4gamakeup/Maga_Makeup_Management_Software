"""Envíos WhatsApp (HU12): envío de la quincena, envío a un cliente e historial; y Configuración
de la Cloud API, solo para el Administrador (ADR 0002, docs/diseno.md)."""

from typing import Annotated, Literal

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.auth import current_user, require_role
from backend.db import get_session
from backend.schemas.auth import CurrentUser
from backend.schemas.envios import (
    ConfigWhatsAppNueva,
    EnvioSalida,
    EstadoWhatsApp,
    PlantillaSalida,
    PruebaConexion,
    ResultadoQuincena,
    ResumenEnvios,
)
from backend.servicios import envios as servicio
from backend.whatsapp import credenciales
from backend.whatsapp.cliente import ErrorWhatsApp, ProveedorWhatsApp, get_whatsapp_client

router = APIRouter(tags=["envios"])

Usuario = Annotated[CurrentUser, Depends(current_user)]
Admin = Annotated[CurrentUser, Depends(require_role())]  # solo el Administrador
WhatsApp = Annotated[ProveedorWhatsApp, Depends(get_whatsapp_client)]
Sesion = Annotated[Session, Depends(get_session)]


@router.get("/envios", response_model=ResumenEnvios)
def resumen(session: Sesion, whatsapp: WhatsApp, _: Usuario) -> ResumenEnvios:
    """Quincena actual, clientes por enviar, los que no aceptan WhatsApp y el historial."""
    return servicio.resumen(session, whatsapp)


@router.post("/envios/quincena", response_model=ResultadoQuincena)
def enviar_quincena(session: Sesion, whatsapp: WhatsApp, usuario: Usuario) -> ResultadoQuincena:
    """HU12 E1, E4: estado de cuenta en PDF a cada cliente con saldo que acepta WhatsApp."""
    return servicio.enviar_quincena(session, whatsapp, usuario.document)


@router.post(
    "/clientes/{cliente_id}/envio-estado-de-cuenta",
    response_model=EnvioSalida,
    status_code=status.HTTP_201_CREATED,
)
def enviar_a_cliente(
    cliente_id: int, session: Sesion, whatsapp: WhatsApp, usuario: Usuario
) -> EnvioSalida:
    """HU12 E2: estado de cuenta a un solo cliente, con saldo o al día. 409 si nunca tuvo
    movimientos o no acepta WhatsApp.
    Si Meta lo rechaza, responde 201 con `estado_entrega = failed` y el motivo en `error`."""
    return servicio.enviar_a_cliente(session, whatsapp, cliente_id, usuario.document)


@router.get("/whatsapp/estado", response_model=EstadoWhatsApp)
def estado_whatsapp(session: Sesion, _: Admin) -> EstadoWhatsApp:
    return servicio.estado_whatsapp(session)


@router.put("/whatsapp/configuracion", response_model=EstadoWhatsApp)
def guardar_configuracion(
    datos: ConfigWhatsAppNueva, session: Sesion, usuario: Admin
) -> EstadoWhatsApp:
    """El Administrador registra el token, los IDs y los secretos de Meta en la app. Los secretos
    en blanco conservan el valor guardado; nunca se devuelven."""
    return servicio.guardar_conexion(session, datos, usuario.document)


@router.delete("/whatsapp/configuracion/{campo}", response_model=EstadoWhatsApp)
def borrar_secreto(
    campo: Literal["access_token", "app_secret", "verify_token", "ultramsg_token"],
    session: Sesion,
    _: Admin,
) -> EstadoWhatsApp:
    """Quita un secreto guardado en la app (vuelve a usarse el de Vercel, si hay)."""
    credenciales.borrar_secreto(session, campo)
    return servicio.estado_whatsapp(session)


@router.post("/whatsapp/probar", response_model=PruebaConexion)
def probar_conexion(whatsapp: WhatsApp, _: Admin) -> PruebaConexion:
    """Consulta el número en el proveedor elegido (Meta o UltraMsg). 502 con su error en español
    si falla."""
    try:
        return PruebaConexion(numero=whatsapp.probar_conexion())
    except ErrorWhatsApp as error:
        raise HTTPException(status.HTTP_502_BAD_GATEWAY, str(error)) from error


@router.get("/whatsapp/plantillas", response_model=list[PlantillaSalida])
def plantillas(_: Admin) -> list[PlantillaSalida]:
    return servicio.lista_plantillas()
