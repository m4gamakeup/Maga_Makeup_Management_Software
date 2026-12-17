"""WhatsApp por UltraMsg, alternable con la Cloud API de Meta (decisión de Sergio, 16 dic 2026).

Ninguna prueba llama a UltraMsg: `urllib.request.urlopen` se reemplaza por un doble (CLAUDE.md).
"""

import base64
import io
import json
import urllib.parse
import urllib.request
from typing import Any

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from backend.config import get_settings
from backend.modelos import ConfigWhatsApp, User
from backend.security.passwords import hash_password
from backend.whatsapp import plantillas
from backend.whatsapp.cliente import ClienteWhatsApp, ErrorWhatsApp, get_whatsapp_client
from backend.whatsapp.ultramsg import ClienteUltraMsg, normalizar_instancia

TOKEN = "ultramsgTokenDePruebaQ7W2"

META = {
    "phone_number_id": "1234567890",
    "business_account_id": "9876543210",
    "app_id": "5555",
    "api_version": "v26.0",
    "access_token": "EAAGtokenDePrueba9Z8Y",
    "app_secret": "",
    "verify_token": "",
    "modo_prueba": False,
}
ULTRAMSG = META | {
    "proveedor": "ultramsg",
    "ultramsg_instance_id": "instance12345",
    "ultramsg_token": TOKEN,
}


@pytest.fixture
def admin(client: TestClient, db: Session) -> TestClient:
    db.add(
        User(
            id=3,
            document="11223344",
            name="Admin Prueba",
            role="admin",
            password_hash=hash_password("AdminPassword123"),
        )
    )
    db.commit()
    respuesta = client.post(
        "/api/auth/login", json={"document": "11223344", "password": "AdminPassword123"}
    )
    assert respuesta.status_code == 200
    return client


class Respuesta(io.BytesIO):
    def __enter__(self) -> "Respuesta":
        return self

    def __exit__(self, *_: Any) -> None:
        self.close()


@pytest.fixture
def peticiones(monkeypatch: pytest.MonkeyPatch) -> list[dict[str, Any]]:
    """Doble de UltraMsg: guarda cada petición y responde lo que haya en `respuestas`."""
    guardadas: list[dict[str, Any]] = []

    def urlopen(req: urllib.request.Request, timeout: int = 0) -> Respuesta:
        guardadas.append(
            {
                "url": req.full_url,
                "metodo": req.get_method(),
                "datos": req.data,
                "agente": req.get_header("User-agent"),
            }
        )
        respuestas = guardadas_respuestas or [{"sent": "true", "message": "ok", "id": 77}]
        return Respuesta(json.dumps(respuestas.pop(0)).encode())

    guardadas_respuestas: list[Any] = []
    monkeypatch.setattr(urllib.request, "urlopen", urlopen)
    guardadas.append({"respuestas": guardadas_respuestas})  # índice 0: cola de respuestas
    return guardadas


def _mensaje() -> dict[str, Any]:
    return plantillas.mensaje(
        plantillas.ESTADO_CUENTA_ACTUALIZADO, ["Laura", "$85.000"], "estado-de-cuenta.pdf"
    )


def test_ultramsg_texto_libre_es_la_plantilla_con_sus_valores():
    texto = plantillas.texto_libre(_mensaje())
    assert texto.startswith("Hola Laura, te enviamos tu estado de cuenta actualizado")
    assert "$85.000" in texto and "{{" not in texto
    assert texto.endswith(plantillas.PIE)


def test_ultramsg_instancia_con_o_sin_prefijo():
    assert normalizar_instancia("12345") == "instance12345"
    assert normalizar_instancia(" instance12345 ") == "instance12345"


def test_ultramsg_sin_credenciales_queda_en_modo_prueba(peticiones):
    cliente = ClienteUltraMsg("", "")
    assert cliente.modo_prueba
    resultado = cliente.enviar_documento("573005550112", b"%PDF", "a.pdf", _mensaje())
    assert resultado.simulado and len(peticiones) == 1  # no hubo petición


def test_ultramsg_envia_el_pdf_con_el_texto_como_pie(peticiones):
    cliente = ClienteUltraMsg("instance12345", TOKEN)
    resultado = cliente.enviar_documento(
        "573005550112", b"%PDF-1.4 hola", "estado-de-cuenta.pdf", _mensaje()
    )
    assert resultado.message_id == "ultramsg-77" and not resultado.simulado
    peticion = peticiones[1]
    assert peticion["url"] == "https://api.ultramsg.com/instance12345/messages/document"
    assert peticion["metodo"] == "POST"
    # Cloudflare responde 403 "error code: 1010" al agente por defecto de urllib.
    assert peticion["agente"] and "Python-urllib" not in peticion["agente"]
    datos = urllib.parse.parse_qs(peticion["datos"].decode())
    assert datos["token"] == [TOKEN]
    assert datos["to"] == ["+573005550112"]
    assert datos["filename"] == ["estado-de-cuenta.pdf"]
    assert base64.b64decode(datos["document"][0]) == b"%PDF-1.4 hola"
    assert datos["caption"] == [plantillas.texto_libre(_mensaje())]


def test_ultramsg_error_del_proveedor_se_informa_en_espanol(peticiones):
    peticiones[0]["respuestas"].append({"error": [{"to": "invalid number"}]})
    cliente = ClienteUltraMsg("instance12345", TOKEN)
    with pytest.raises(ErrorWhatsApp, match="UltraMsg rechazó la petición: to: invalid number"):
        cliente.enviar_documento("573005550112", b"%PDF", "a.pdf", _mensaje())


def test_ultramsg_probar_conexion(peticiones):
    peticiones[0]["respuestas"].extend(
        [
            {"status": {"accountStatus": {"status": "authenticated", "substatus": "connected"}}},
            {"id": "573005550112@c.us", "name": "Maga Make Up"},
        ]
    )
    assert ClienteUltraMsg("12345", TOKEN).probar_conexion() == "+573005550112"
    assert "instance/status" in peticiones[1]["url"]


def test_ultramsg_probar_conexion_sin_vincular(peticiones):
    peticiones[0]["respuestas"].append({"status": {"accountStatus": {"status": "qr"}}})
    with pytest.raises(ErrorWhatsApp, match="no está vinculada"):
        ClienteUltraMsg("instance12345", TOKEN).probar_conexion()


# --- Alternar el proveedor desde Configuración ------------------------------------------------


def test_ultramsg_admin_alterna_entre_cloud_api_y_ultramsg(admin: TestClient, db: Session):
    estado = admin.put("/api/whatsapp/configuracion", json=META).json()
    assert estado["proveedor"] == "cloud_api"
    assert isinstance(get_whatsapp_client(db), ClienteWhatsApp)

    respuesta = admin.put("/api/whatsapp/configuracion", json=ULTRAMSG)
    assert respuesta.status_code == 200, respuesta.text
    estado = respuesta.json()
    assert estado["proveedor"] == "ultramsg" and estado["proveedor_origen"] == "app"
    assert estado["configurado"] is True and estado["modo_prueba"] is False
    assert estado["ultramsg_instance_id"] == "instance12345"
    assert estado["ultramsg_token_final"] == "Q7W2"
    assert TOKEN not in json.dumps(estado)
    fila = db.get(ConfigWhatsApp, 1)
    db.refresh(fila)
    assert TOKEN not in (fila.ultramsg_token_cifrado or "")  # cifrado en la base
    cliente = get_whatsapp_client(db)
    assert isinstance(cliente, ClienteUltraMsg) and cliente.token == TOKEN

    # Volver a Meta: lo de Meta sigue guardado y lo de UltraMsg también.
    estado = admin.put(
        "/api/whatsapp/configuracion", json=ULTRAMSG | {"proveedor": "cloud_api"}
    ).json()
    assert estado["proveedor"] == "cloud_api" and estado["token_final"] == "9Z8Y"
    assert estado["ultramsg_token_configurado"] is True
    assert isinstance(get_whatsapp_client(db), ClienteWhatsApp)


def test_ultramsg_sin_token_queda_en_modo_prueba(admin: TestClient, db: Session):
    estado = admin.put("/api/whatsapp/configuracion", json=ULTRAMSG | {"ultramsg_token": ""}).json()
    assert estado["configurado"] is False and estado["modo_prueba"] is True
    assert get_whatsapp_client(db).modo_prueba


def test_ultramsg_quitar_token_guardado(admin: TestClient):
    admin.put("/api/whatsapp/configuracion", json=ULTRAMSG)
    estado = admin.delete("/api/whatsapp/configuracion/ultramsg_token").json()
    assert estado["ultramsg_token_configurado"] is False and estado["modo_prueba"] is True


def test_ultramsg_datos_invalidos(admin: TestClient):
    respuesta = admin.put(
        "/api/whatsapp/configuracion",
        json=ULTRAMSG | {"ultramsg_instance_id": "mi instancia", "ultramsg_token": "a b"},
    )
    assert respuesta.status_code == 422
    campos = {e["loc"][-1] for e in respuesta.json()["detail"]}
    assert campos == {"ultramsg_instance_id", "ultramsg_token"}


def test_ultramsg_desde_variables_de_entorno(
    admin: TestClient, db: Session, monkeypatch: pytest.MonkeyPatch
):
    monkeypatch.setenv("WHATSAPP_PROVIDER", "ultramsg")
    monkeypatch.setenv("ULTRAMSG_INSTANCE_ID", "instance999")
    monkeypatch.setenv("ULTRAMSG_TOKEN", TOKEN)
    get_settings.cache_clear()
    estado = admin.get("/api/whatsapp/estado").json()
    assert estado["proveedor"] == "ultramsg" and estado["proveedor_origen"] == "entorno"
    assert estado["configurado"] is True and estado["origen"]["ultramsg_token"] == "entorno"
    cliente = get_whatsapp_client(db)
    assert isinstance(cliente, ClienteUltraMsg) and cliente.instance_id == "instance999"
