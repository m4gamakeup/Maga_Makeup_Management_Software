"""HU12 · Enviar estado de cuenta por WhatsApp: E1 a E4, más modo de prueba, cliente sin
WhatsApp, fallos de Meta, reintento de la quincena, webhook firmado y Configuración (Admin).

Ninguna prueba llama a Meta: `get_whatsapp_client` se reemplaza por un doble (CLAUDE.md).
"""

import hashlib
import hmac
import json
from collections.abc import Iterator
from typing import Any

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.config import get_settings
from backend.main import app
from backend.modelos import (
    Cliente,
    ConfigWhatsApp,
    DetallePedido,
    Deuda,
    EnvioEstadoCuenta,
    Pedido,
    User,
)
from backend.security.passwords import hash_password
from backend.servicios.cartera import al_cambiar_estado
from backend.whatsapp.cliente import (
    ClienteWhatsApp,
    ErrorWhatsApp,
    ResultadoEnvio,
    get_whatsapp_client,
)

SECRETO = "secreto-de-la-app-de-meta"


class WhatsAppDoble(ClienteWhatsApp):
    """Guarda cada envío en vez de llamar a Meta. `falla_para`: teléfonos que Meta rechaza."""

    def __init__(self, modo_prueba: bool = False) -> None:
        super().__init__("token", "123", modo_prueba=modo_prueba)
        self.enviados: list[dict[str, Any]] = []
        self.falla_para: set[str] = set()

    def enviar_documento(self, telefono_e164, pdf, nombre_archivo, plantilla) -> ResultadoEnvio:
        if self.modo_prueba:
            return ResultadoEnvio(message_id="prueba-1", simulado=True)
        if telefono_e164 in self.falla_para:
            raise ErrorWhatsApp("Meta rechazó la petición (400): número no válido")
        assert pdf.startswith(b"%PDF")
        self.enviados.append(
            {"telefono": telefono_e164, "archivo": nombre_archivo, "plantilla": plantilla}
        )
        return ResultadoEnvio(message_id=f"wamid.{len(self.enviados)}")


@pytest.fixture
def whatsapp() -> Iterator[WhatsAppDoble]:
    doble = WhatsAppDoble()
    app.dependency_overrides[get_whatsapp_client] = lambda: doble
    yield doble
    app.dependency_overrides.pop(get_whatsapp_client, None)


def _deuda(db: Session, cliente: Cliente, producto, cantidad: int = 2) -> Deuda:
    pedido = Pedido(
        cliente_id=cliente.id,
        modalidad_pago="credito",
        estado="despachado",
        total=producto.valor_venta * cantidad,
        detalle=[
            DetallePedido(
                producto_id=producto.id, cantidad=cantidad, valor_unitario=producto.valor_venta
            )
        ],
    )
    db.add(pedido)
    db.commit()
    db.refresh(pedido)
    deuda = al_cambiar_estado(db, pedido, "entregado")
    db.commit()
    assert deuda is not None
    return deuda


def _clienta(db: Session, nombre: str, telefono: str, acepta: bool = True) -> Cliente:
    c = Cliente(
        nombre=nombre,
        telefono=telefono,
        direccion_trabajo="CC Gran Plaza",
        direccion_residencia="Carrera 50 # 10-12, Medellín",
        acepta_whatsapp=acepta,
    )
    db.add(c)
    db.commit()
    return c


@pytest.fixture
def laura(db: Session, cliente: Cliente) -> Cliente:
    cliente.acepta_whatsapp = True
    db.commit()
    return cliente


# --- E1 · Envío quincenal ----------------------------------------------------------------


def test_hu12_e1_envio_quincenal_a_cada_cliente_con_saldo(
    contador: TestClient, db: Session, laura, productos, whatsapp
):
    labial, polvo = productos
    _deuda(db, laura, labial)
    ana = _clienta(db, "Ana Ruiz", "3015550199")
    _deuda(db, ana, polvo, 1)

    respuesta = contador.post("/api/envios/quincena")
    assert respuesta.status_code == 200, respuesta.text
    cuerpo = respuesta.json()
    assert {e["cliente"]["nombre"] for e in cuerpo["enviados"]} == {"Laura Gómez", "Ana Ruiz"}
    assert cuerpo["fallidos"] == [] and cuerpo["omitidos"] == []
    assert {e["telefono"] for e in whatsapp.enviados} == {"573005550112", "573015550199"}
    plantilla = whatsapp.enviados[0]["plantilla"]
    assert plantilla["name"] == "estado_cuenta_quincenal"
    assert plantilla["components"][0]["type"] == "header"
    assert all(
        e["tipo"] == "quincenal" and e["estado_entrega"] == "sent" for e in cuerpo["enviados"]
    )
    assert {e.saldo_enviado for e in db.scalars(select(EnvioEstadoCuenta))} == {50_000, 38_000}


def test_hu12_e1_reenviar_la_quincena_no_repite_y_reintenta_fallidos(
    contador: TestClient, db: Session, laura, productos, whatsapp
):
    labial, polvo = productos
    _deuda(db, laura, labial)
    ana = _clienta(db, "Ana Ruiz", "3015550199")
    _deuda(db, ana, polvo, 1)
    whatsapp.falla_para = {"573015550199"}

    primero = contador.post("/api/envios/quincena").json()
    assert [e["cliente"]["nombre"] for e in primero["fallidos"]] == ["Ana Ruiz"]
    assert "número no válido" in primero["fallidos"][0]["error"]

    whatsapp.falla_para = set()
    segundo = contador.post("/api/envios/quincena").json()
    assert [e["cliente"]["nombre"] for e in segundo["enviados"]] == ["Ana Ruiz"]
    assert [(o["cliente"]["nombre"], o["motivo"]) for o in segundo["omitidos"]] == [
        ("Laura Gómez", "ya_enviado")
    ]


def test_hu12_e1_cliente_sin_whatsapp_se_salta_e_informa(
    contador: TestClient, db: Session, laura, productos, whatsapp
):
    labial, polvo = productos
    _deuda(db, laura, labial)
    ana = _clienta(db, "Ana Ruiz", "3015550199", acepta=False)
    _deuda(db, ana, polvo, 1)

    cuerpo = contador.post("/api/envios/quincena").json()
    assert [e["cliente"]["nombre"] for e in cuerpo["enviados"]] == ["Laura Gómez"]
    assert cuerpo["omitidos"] == [
        {
            "cliente": {"id": ana.id, "nombre": "Ana Ruiz", "telefono": "3015550199"},
            "saldo": 38_000,
            "motivo": "no_acepta_whatsapp",
        }
    ]
    resumen = contador.get("/api/envios").json()
    assert [o["cliente"]["nombre"] for o in resumen["no_aceptan"]] == ["Ana Ruiz"]


# --- E2 · Envío a un cliente -------------------------------------------------------------


def test_hu12_e2_envio_a_un_solo_cliente(
    contador: TestClient, db: Session, laura, productos, whatsapp
):
    _deuda(db, laura, productos[0])
    respuesta = contador.post(f"/api/clientes/{laura.id}/envio-estado-de-cuenta")
    assert respuesta.status_code == 201, respuesta.text
    envio = respuesta.json()
    assert envio["tipo"] == "individual"
    assert envio["saldo_enviado"] == 50_000
    assert envio["simulado"] is False
    [enviado] = whatsapp.enviados
    assert enviado["telefono"] == "573005550112"
    assert enviado["archivo"].startswith("estado-de-cuenta-3005550112-")
    assert enviado["plantilla"]["name"] == "estado_cuenta_actualizado"
    textos = [p["text"] for p in enviado["plantilla"]["components"][1]["parameters"]]
    assert textos == ["Laura", "$50.000"]


def test_hu12_e2_cliente_que_no_acepta_whatsapp_da_conflicto(
    contador: TestClient, db: Session, cliente, productos, whatsapp
):
    _deuda(db, cliente, productos[0])  # la clienta del conftest no acepta WhatsApp
    respuesta = contador.post(f"/api/clientes/{cliente.id}/envio-estado-de-cuenta")
    assert respuesta.status_code == 409
    assert whatsapp.enviados == []


def test_hu12_e2_meta_rechaza_queda_registrado_como_fallido(
    contador: TestClient, db: Session, laura, productos, whatsapp
):
    _deuda(db, laura, productos[0])
    whatsapp.falla_para = {"573005550112"}
    envio = contador.post(f"/api/clientes/{laura.id}/envio-estado-de-cuenta").json()
    assert envio["estado_entrega"] == "failed"
    assert "número no válido" in envio["error"]
    # Un envío fallido no cuenta como último envío (E3).
    estado = contador.get(f"/api/clientes/{laura.id}/estado-de-cuenta").json()
    assert estado["ultimo_envio"] is None


def test_hu12_cliente_inexistente_da_404(contador: TestClient, whatsapp):
    assert contador.post("/api/clientes/999/envio-estado-de-cuenta").status_code == 404


# --- E3 · Registro del envío -------------------------------------------------------------


def test_hu12_e3_consultar_el_cliente_muestra_el_ultimo_envio(
    contador: TestClient, db: Session, laura, productos, whatsapp
):
    _deuda(db, laura, productos[0])
    estado = contador.get(f"/api/clientes/{laura.id}/estado-de-cuenta").json()
    assert estado["ultimo_envio"] is None

    envio = contador.post(f"/api/clientes/{laura.id}/envio-estado-de-cuenta").json()

    estado = contador.get(f"/api/clientes/{laura.id}/estado-de-cuenta").json()
    assert estado["ultimo_envio"]["fecha"] == envio["fecha"]
    assert estado["ultimo_envio"]["simulado"] is False
    fila = next(c for c in contador.get("/api/clientes/lista").json() if c["id"] == laura.id)
    assert fila["ultimo_envio_estado_cuenta"] == envio["fecha"]


# --- E4 · Cliente al día -----------------------------------------------------------------


def test_hu12_e4_cliente_al_dia_no_recibe_estado_de_cuenta(
    contador: TestClient, db: Session, laura, productos, whatsapp
):
    deuda = _deuda(db, laura, productos[0])
    deuda.saldo = 0
    deuda.estado = "cerrada"
    db.commit()

    cuerpo = contador.post("/api/envios/quincena").json()
    assert cuerpo == {"modo_prueba": False, "enviados": [], "fallidos": [], "omitidos": []}
    assert whatsapp.enviados == []


def test_hu12_e2_envio_manual_a_cliente_al_dia(
    contador: TestClient, db: Session, laura, productos, whatsapp
):
    """Decisión de Sergio (16 dic 2026): el envío a un solo cliente también sale si está al día."""
    deuda = _deuda(db, laura, productos[0])
    deuda.saldo = 0
    deuda.estado = "cerrada"
    db.commit()
    respuesta = contador.post(f"/api/clientes/{laura.id}/envio-estado-de-cuenta")
    assert respuesta.status_code == 201, respuesta.text
    assert respuesta.json()["saldo_enviado"] == 0
    [enviado] = whatsapp.enviados
    assert enviado["telefono"] == "573005550112"


def test_hu12_e2_cliente_sin_movimientos_da_conflicto(contador: TestClient, laura, whatsapp):
    respuesta = contador.post(f"/api/clientes/{laura.id}/envio-estado-de-cuenta")
    assert respuesta.status_code == 409
    assert "no tiene compras ni abonos" in respuesta.text
    assert whatsapp.enviados == []


# --- Modo de prueba ----------------------------------------------------------------------


def test_hu12_modo_de_prueba_registra_simulado_sin_llamar_a_meta(
    contador: TestClient, db: Session, laura, productos
):
    doble = WhatsAppDoble(modo_prueba=True)
    app.dependency_overrides[get_whatsapp_client] = lambda: doble
    try:
        _deuda(db, laura, productos[0])
        cuerpo = contador.post("/api/envios/quincena").json()
        assert cuerpo["modo_prueba"] is True
        assert cuerpo["enviados"][0]["simulado"] is True
        assert doble.enviados == []
        assert contador.get("/api/envios").json()["modo_prueba"] is True
    finally:
        app.dependency_overrides.pop(get_whatsapp_client, None)


def test_hu12_sin_credenciales_el_cliente_real_simula():
    cliente = ClienteWhatsApp("", "")
    assert cliente.modo_prueba
    resultado = cliente.enviar_documento("573005550112", b"%PDF", "a.pdf", {})
    assert resultado.simulado


# --- Inicio ------------------------------------------------------------------------------


def test_hu12_inicio_contador_envio_quincenal_pendiente(
    contador: TestClient, db: Session, laura, productos, whatsapp
):
    _deuda(db, laura, productos[0])
    antes = contador.get("/api/inicio").json()
    assert antes["envio_quincenal_pendiente"] is True
    assert antes["clientes_por_enviar"] == 1
    contador.post("/api/envios/quincena")
    despues = contador.get("/api/inicio").json()
    assert despues["envio_quincenal_pendiente"] is False
    assert despues["clientes_por_enviar"] == 0


def test_hu12_inicio_cuenta_envios_fallidos(
    contador: TestClient, db: Session, laura, productos, whatsapp
):
    _deuda(db, laura, productos[0])
    whatsapp.falla_para = {"573005550112"}
    contador.post("/api/envios/quincena")
    assert contador.get("/api/inicio").json()["envios_fallidos"] == 1


# --- Webhook -----------------------------------------------------------------------------


def _estado(message_id: str, status: str) -> bytes:
    return json.dumps(
        {"entry": [{"changes": [{"value": {"statuses": [{"id": message_id, "status": status}]}}]}]}
    ).encode()


def _firmar(cuerpo: bytes) -> str:
    return "sha256=" + hmac.new(SECRETO.encode(), cuerpo, hashlib.sha256).hexdigest()


def test_hu12_webhook_actualiza_el_estado_de_entrega(
    contador: TestClient, db: Session, laura, productos, whatsapp, monkeypatch
):
    monkeypatch.setenv("WHATSAPP_APP_SECRET", SECRETO)
    get_settings.cache_clear()
    _deuda(db, laura, productos[0])
    contador.post(f"/api/clientes/{laura.id}/envio-estado-de-cuenta")
    for status in ("read", "delivered"):  # llegan en desorden: leído no vuelve a entregado
        cuerpo = _estado("wamid.1", status)
        respuesta = contador.post(
            "/api/whatsapp/webhook",
            content=cuerpo,
            headers={"X-Hub-Signature-256": _firmar(cuerpo), "Content-Type": "application/json"},
        )
        assert respuesta.status_code == 200
    envio = db.scalar(select(EnvioEstadoCuenta))
    db.refresh(envio)
    assert envio.estado_entrega == "read"


def test_hu12_webhook_sin_firma_valida_se_rechaza(client: TestClient, monkeypatch):
    monkeypatch.setenv("WHATSAPP_APP_SECRET", SECRETO)
    get_settings.cache_clear()
    cuerpo = _estado("wamid.1", "read")
    respuesta = client.post(
        "/api/whatsapp/webhook", content=cuerpo, headers={"X-Hub-Signature-256": "sha256=malo"}
    )
    assert respuesta.status_code == 401


def test_hu12_webhook_sin_secreto_configurado_rechaza_todo(client: TestClient):
    cuerpo = _estado("wamid.1", "read")
    respuesta = client.post("/api/whatsapp/webhook", content=cuerpo)
    assert respuesta.status_code == 401


def test_hu12_webhook_verificacion_de_meta(client: TestClient, monkeypatch):
    monkeypatch.setenv("WHATSAPP_VERIFY_TOKEN", "token-acordado")
    get_settings.cache_clear()
    ok = client.get(
        "/api/whatsapp/webhook",
        params={
            "hub.mode": "subscribe",
            "hub.verify_token": "token-acordado",
            "hub.challenge": "42",
        },
    )
    assert ok.status_code == 200 and ok.text == "42"
    malo = client.get(
        "/api/whatsapp/webhook",
        params={"hub.mode": "subscribe", "hub.verify_token": "otro", "hub.challenge": "42"},
    )
    assert malo.status_code == 403


# --- Configuración (solo Administrador) --------------------------------------------------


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


def test_hu12_configuracion_solo_para_el_administrador(contador: TestClient, whatsapp):
    assert contador.get("/api/whatsapp/estado").status_code == 403
    assert contador.get("/api/whatsapp/plantillas").status_code == 403


def test_hu12_configuracion_no_muestra_secretos(admin: TestClient, whatsapp, monkeypatch):
    monkeypatch.setenv("WHATSAPP_ACCESS_TOKEN", "EAAG-secreto")
    get_settings.cache_clear()
    estado = admin.get("/api/whatsapp/estado").json()
    assert estado["token_configurado"] is True
    assert "EAAG-secreto" not in json.dumps(estado)
    assert estado["webhook_ruta"] == "/api/whatsapp/webhook"


def test_hu12_plantillas_con_vista_previa(admin: TestClient):
    plantillas = admin.get("/api/whatsapp/plantillas").json()
    assert [p["nombre"] for p in plantillas] == [
        "estado_cuenta_quincenal",
        "estado_cuenta_actualizado",
    ]
    assert all(p["categoria"] == "UTILITY" for p in plantillas)
    assert "{{" not in plantillas[0]["vista_previa"]


# --- Conexión registrada desde Configuración (decisión de Sergio, 15 dic 2026) --------------

CONEXION = {
    "phone_number_id": "1234567890",
    "business_account_id": "9876543210",
    "app_id": "5555",
    "api_version": "v26.0",
    "access_token": "EAAGtokenDePrueba9Z8Y",
    "app_secret": SECRETO,
    "verify_token": "token-de-la-app",
    "modo_prueba": False,
}


def test_hu12_admin_registra_la_conexion_sin_variables_de_entorno(admin: TestClient, db: Session):
    respuesta = admin.put("/api/whatsapp/configuracion", json=CONEXION)
    assert respuesta.status_code == 200, respuesta.text
    estado = respuesta.json()
    assert estado["configurado"] is True and estado["modo_prueba"] is False
    assert estado["phone_number_id"] == "1234567890"
    assert estado["token_final"] == "9Z8Y"
    assert estado["origen"]["access_token"] == "app"
    texto = json.dumps(estado)
    assert "EAAGtokenDePrueba" not in texto and SECRETO not in texto
    fila = db.get(ConfigWhatsApp, 1)
    db.refresh(fila)
    assert "EAAGtokenDePrueba" not in (fila.access_token_cifrado or "")  # cifrado en la base

    # El cliente de Meta usa lo guardado en la app.
    cliente = get_whatsapp_client(db)
    assert cliente.access_token == "EAAGtokenDePrueba9Z8Y"
    assert cliente.phone_number_id == "1234567890"
    assert not cliente.modo_prueba


def test_hu12_secreto_en_blanco_conserva_el_guardado(admin: TestClient, db: Session):
    admin.put("/api/whatsapp/configuracion", json=CONEXION)
    otra = CONEXION | {
        "access_token": "",
        "app_secret": "",
        "verify_token": "",
        "modo_prueba": True,
    }
    estado = admin.put("/api/whatsapp/configuracion", json=otra).json()
    assert estado["token_configurado"] is True and estado["token_final"] == "9Z8Y"
    assert estado["modo_prueba"] is True and estado["modo_prueba_guardado"] is True
    assert get_whatsapp_client(db).modo_prueba


def test_hu12_borrar_token_guardado(admin: TestClient):
    admin.put("/api/whatsapp/configuracion", json=CONEXION)
    estado = admin.delete("/api/whatsapp/configuracion/access_token").json()
    assert estado["token_configurado"] is False and estado["modo_prueba"] is True


def test_hu12_conexion_con_datos_invalidos(admin: TestClient):
    respuesta = admin.put(
        "/api/whatsapp/configuracion",
        json=CONEXION | {"phone_number_id": "12-34", "api_version": "26", "access_token": "a b"},
    )
    assert respuesta.status_code == 422
    campos = {e["loc"][-1] for e in respuesta.json()["detail"]}
    assert campos == {"phone_number_id", "api_version", "access_token"}


def test_hu12_solo_el_admin_registra_la_conexion(contador: TestClient):
    assert contador.put("/api/whatsapp/configuracion", json=CONEXION).status_code == 403


def test_hu12_webhook_usa_el_secreto_guardado_en_la_app(admin: TestClient):
    admin.put("/api/whatsapp/configuracion", json=CONEXION)
    cuerpo = _estado("wamid.x", "read")
    ok = admin.post(
        "/api/whatsapp/webhook", content=cuerpo, headers={"X-Hub-Signature-256": _firmar(cuerpo)}
    )
    assert ok.status_code == 200
    reto = admin.get(
        "/api/whatsapp/webhook",
        params={
            "hub.mode": "subscribe",
            "hub.verify_token": "token-de-la-app",
            "hub.challenge": "7",
        },
    )
    assert reto.text == "7"
