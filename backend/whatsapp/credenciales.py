"""Conexión con la Cloud API de Meta: lo que registró el Administrador en Configuración (tabla
`config_whatsapp`, secretos cifrados) y, campo por campo, las variables de entorno de respaldo.

Todo lo que necesita hablar con Meta (cliente, webhook, script de plantillas) lee de aquí.
"""

import base64
import hashlib
from dataclasses import dataclass
from datetime import UTC, datetime

from cryptography.fernet import Fernet, InvalidToken
from sqlalchemy.orm import Session

from backend.config import get_settings
from backend.modelos import ConfigWhatsApp

FILA = 1
VERSION_POR_DEFECTO = "v26.0"
CLOUD_API = "cloud_api"
ULTRAMSG = "ultramsg"
PROVEEDORES = (CLOUD_API, ULTRAMSG)


def _fernet() -> Fernet:
    settings = get_settings()
    if settings.whatsapp_encryption_key:
        return Fernet(settings.whatsapp_encryption_key.encode())
    # Sin llave propia: una derivada de SESSION_SECRET, con un prefijo para no reutilizarla igual.
    semilla = hashlib.sha256(b"maga-whatsapp:" + settings.session_secret.encode()).digest()
    return Fernet(base64.urlsafe_b64encode(semilla))


def cifrar(texto: str) -> str:
    return _fernet().encrypt(texto.encode()).decode()


def descifrar(cifrado: str | None) -> str:
    """'' si no hay valor o ya no se puede leer (cambió la llave): hay que escribirlo otra vez."""
    if not cifrado:
        return ""
    try:
        return _fernet().decrypt(cifrado.encode()).decode()
    except InvalidToken:
        return ""


@dataclass(frozen=True)
class Credenciales:
    access_token: str
    phone_number_id: str
    business_account_id: str
    app_id: str
    app_secret: str
    verify_token: str
    api_version: str
    modo_prueba: bool
    # De dónde salió cada dato: "app" (Configuración), "entorno" (Vercel) o "" (falta).
    origen: dict[str, str]
    token_final: str  # últimos 4 caracteres del token, para reconocerlo sin mostrarlo
    # Proveedor elegido (Configuración gana; luego WHATSAPP_PROVIDER; si no, la Cloud API).
    proveedor: str = CLOUD_API
    proveedor_origen: str = ""  # "app", "entorno" o "" (por defecto)
    ultramsg_instance_id: str = ""
    ultramsg_token: str = ""
    ultramsg_token_final: str = ""


def fila(session: Session) -> ConfigWhatsApp | None:
    return session.get(ConfigWhatsApp, FILA)


def cargar(session: Session | None) -> Credenciales:
    """La conexión vigente: lo guardado en la app gana; lo que falta se toma del entorno."""
    s = get_settings()
    f = fila(session) if session is not None else None
    app = {
        "access_token": descifrar(f.access_token_cifrado) if f else "",
        "phone_number_id": (f.phone_number_id or "") if f else "",
        "business_account_id": (f.business_account_id or "") if f else "",
        "app_id": (f.app_id or "") if f else "",
        "app_secret": descifrar(f.app_secret_cifrado) if f else "",
        "verify_token": descifrar(f.verify_token_cifrado) if f else "",
        "ultramsg_instance_id": (f.ultramsg_instance_id or "") if f else "",
        "ultramsg_token": descifrar(f.ultramsg_token_cifrado) if f else "",
    }
    entorno = {
        "access_token": s.whatsapp_access_token,
        "phone_number_id": s.whatsapp_phone_number_id,
        "business_account_id": s.whatsapp_business_account_id,
        "app_id": s.whatsapp_app_id,
        "app_secret": s.whatsapp_app_secret,
        "verify_token": s.whatsapp_verify_token,
        "ultramsg_instance_id": s.ultramsg_instance_id,
        "ultramsg_token": s.ultramsg_token,
    }
    valores: dict[str, str] = {}
    origen: dict[str, str] = {}
    for campo in app:
        if app[campo]:
            valores[campo], origen[campo] = app[campo], "app"
        elif entorno[campo]:
            valores[campo], origen[campo] = entorno[campo].strip(), "entorno"
        else:
            valores[campo], origen[campo] = "", ""
    token = valores["access_token"]
    proveedor, proveedor_origen = _proveedor(f.proveedor if f else None, s.whatsapp_provider)
    ultramsg_final = (
        (f.ultramsg_token_final or "")
        if f and origen["ultramsg_token"] == "app"
        else valores["ultramsg_token"][-4:]
    )
    return Credenciales(
        **valores,
        proveedor=proveedor,
        proveedor_origen=proveedor_origen,
        ultramsg_token_final=ultramsg_final,
        api_version=(f.api_version if f and f.api_version else s.whatsapp_api_version)
        or VERSION_POR_DEFECTO,
        modo_prueba=s.whatsapp_test_mode or bool(f and f.modo_prueba),
        origen=origen,
        token_final=(
            (f.access_token_final or "") if origen["access_token"] == "app" else token[-4:]
        ),
    )


def _proveedor(guardado: str | None, entorno: str) -> tuple[str, str]:
    """El proveedor vigente y de dónde sale. Un valor desconocido en el entorno se ignora."""
    if guardado in PROVEEDORES:
        return guardado, "app"
    valor = (entorno or "").strip().lower()
    if valor in PROVEEDORES:
        return valor, "entorno"
    return CLOUD_API, ""


def guardar(
    session: Session,
    usuario_id: int | None,
    *,
    phone_number_id: str | None,
    business_account_id: str | None,
    app_id: str | None,
    api_version: str | None,
    access_token: str | None,
    app_secret: str | None,
    verify_token: str | None,
    modo_prueba: bool,
    proveedor: str | None = None,
    ultramsg_instance_id: str | None = None,
    ultramsg_token: str | None = None,
) -> ConfigWhatsApp:
    """Guarda lo que escribió el Administrador. Un secreto en blanco conserva el anterior; los
    datos visibles se reemplazan tal cual (en blanco = usar el del entorno)."""
    f = fila(session)
    if f is None:
        f = ConfigWhatsApp(id=FILA)
        session.add(f)
    f.phone_number_id = phone_number_id or None
    f.business_account_id = business_account_id or None
    f.app_id = app_id or None
    f.api_version = api_version or None
    if access_token:
        f.access_token_cifrado = cifrar(access_token)
        f.access_token_final = access_token[-4:]
    if app_secret:
        f.app_secret_cifrado = cifrar(app_secret)
    if verify_token:
        f.verify_token_cifrado = cifrar(verify_token)
    f.modo_prueba = modo_prueba
    if proveedor is not None:
        f.proveedor = proveedor if proveedor in PROVEEDORES else None
    if ultramsg_instance_id is not None:
        f.ultramsg_instance_id = ultramsg_instance_id or None
    if ultramsg_token:
        f.ultramsg_token_cifrado = cifrar(ultramsg_token)
        f.ultramsg_token_final = ultramsg_token[-4:]
    f.actualizado_por = usuario_id
    f.actualizado_en = datetime.now(UTC)
    session.commit()
    return f


def borrar_secreto(session: Session, campo: str) -> None:
    """Quita un secreto guardado en la app (vuelve a usarse el del entorno, si hay)."""
    f = fila(session)
    if f is None:
        return
    if campo == "access_token":
        f.access_token_cifrado = None
        f.access_token_final = None
    elif campo == "app_secret":
        f.app_secret_cifrado = None
    elif campo == "verify_token":
        f.verify_token_cifrado = None
    elif campo == "ultramsg_token":
        f.ultramsg_token_cifrado = None
        f.ultramsg_token_final = None
    session.commit()
