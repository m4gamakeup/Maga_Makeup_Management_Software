"""HU14 · Registrar abono: E1 a E4, más permisos, deuda cerrada, estado de cuenta, PDF e Inicio.

Las deudas nacen con el punto único de HU10 (`al_cambiar_estado`), como en la app.
"""

from datetime import UTC, datetime, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from backend.modelos import Abono, Cliente, DetallePedido, Deuda, Pedido, Producto
from backend.schemas.cartera import EstadoCuenta
from backend.servicios import abonos as servicio_abonos
from backend.servicios.cartera import al_cambiar_estado
from backend.servicios.estado_cuenta_pdf import generar_pdf

# En conftest: "Labial mate" vale $25.000 y "Polvo compacto" $38.000.


def _deuda(
    db: Session,
    cliente: Cliente,
    lineas: list[tuple[Producto, int]],
    creado_en: datetime | None = None,
) -> Deuda:
    """Un pedido a crédito < $100.000 que se entrega: nace su deuda (HU10)."""
    pedido = Pedido(
        cliente_id=cliente.id,
        modalidad_pago="credito",
        estado="despachado",
        total=sum(p.valor_venta * c for p, c in lineas),
        creado_en=creado_en or datetime.now(UTC),
        detalle=[
            DetallePedido(producto_id=p.id, cantidad=c, valor_unitario=p.valor_venta)
            for p, c in lineas
        ],
    )
    db.add(pedido)
    db.commit()
    deuda = al_cambiar_estado(db, pedido, "entregado")
    db.commit()
    assert deuda is not None
    return deuda


@pytest.fixture
def deuda(db: Session, cliente, productos) -> Deuda:
    labial, polvo = productos
    return _deuda(db, cliente, [(labial, 1), (polvo, 1)])  # saldo $63.000


def _abonar(cliente_http: TestClient, deuda_id: int, **datos):
    cuerpo = {"valor": 20_000, "medio": "efectivo"} | datos
    return cliente_http.post(f"/api/deudas/{deuda_id}/abonos", json=cuerpo)


def _mensaje(respuesta) -> tuple[str, str]:
    detalle = respuesta.json()["detail"][0]
    return detalle["loc"][-1], detalle["msg"]


# --- E1 · Abono válido -----------------------------------------------------------------------


def test_hu14_e1_abono_valido_baja_el_saldo(contador: TestClient, db: Session, deuda: Deuda):
    respuesta = _abonar(contador, deuda.id, valor=20_000)

    assert respuesta.status_code == 201
    cuerpo = respuesta.json()
    assert (cuerpo["saldo_anterior"], cuerpo["saldo"], cuerpo["saldada"]) == (63_000, 43_000, False)
    assert cuerpo["abono"]["valor"] == 20_000
    assert cuerpo["abono"]["medio"] == "efectivo"
    db.refresh(deuda)
    assert (deuda.saldo, deuda.estado) == (43_000, "abierta")


def test_hu14_e1_varios_abonos_se_acumulan(contador: TestClient, db: Session, deuda: Deuda):
    _abonar(contador, deuda.id, valor=10_000)
    respuesta = _abonar(contador, deuda.id, valor=3_000)

    assert respuesta.json()["saldo"] == 50_000
    assert db.scalar(select(func.count()).select_from(Abono)) == 2


def test_hu14_e1_la_duena_tambien_registra_abonos(duena: TestClient, deuda: Deuda):
    """Tema abierto 5 de CONTEXTO.md: Dueña y Contador registran abonos."""
    assert _abonar(duena, deuda.id).status_code == 201


def test_hu14_e1_guarda_quien_registra(contador: TestClient, db: Session, deuda: Deuda):
    _abonar(contador, deuda.id)
    assert db.scalar(select(Abono.registrado_por)) is not None


# --- E2 · Medio de pago ----------------------------------------------------------------------


@pytest.mark.parametrize("medio", ["transferencia_bancolombia", "transferencia_nequi"])
def test_hu14_e2_transferencia_con_comprobante(
    contador: TestClient, db: Session, deuda: Deuda, medio: str
):
    respuesta = _abonar(contador, deuda.id, medio=medio, comprobante="  M123456 ")

    assert respuesta.status_code == 201
    assert respuesta.json()["abono"]["comprobante"] == "M123456"


def test_hu14_e2_solo_efectivo_o_transferencia(contador: TestClient, db: Session, deuda: Deuda):
    for medio in ("tarjeta", "cheque", "", None):
        respuesta = _abonar(contador, deuda.id, medio=medio)
        assert respuesta.status_code == 422
        assert _mensaje(respuesta) == (
            "medio",
            "El medio de pago debe ser efectivo o transferencia (Bancolombia o Nequi).",
        )
    db.refresh(deuda)
    assert deuda.saldo == 63_000


def test_hu14_e2_transferencia_sin_comprobante_se_rechaza(
    contador: TestClient, db: Session, deuda: Deuda
):
    for comprobante in (None, "", "   "):
        respuesta = _abonar(
            contador, deuda.id, medio="transferencia_nequi", comprobante=comprobante
        )
        assert respuesta.status_code == 422
        assert _mensaje(respuesta) == (
            "comprobante",
            "Escribe el número de comprobante de la transferencia.",
        )


def test_hu14_e2_efectivo_no_guarda_comprobante(contador: TestClient, deuda: Deuda):
    respuesta = _abonar(contador, deuda.id, medio="efectivo", comprobante="123")
    assert respuesta.json()["abono"]["comprobante"] is None


# --- E3 · Abono que salda la deuda -------------------------------------------------------------


def test_hu14_e3_abono_igual_al_saldo_deja_la_deuda_en_cero(
    contador: TestClient, db: Session, deuda: Deuda
):
    respuesta = _abonar(contador, deuda.id, valor=63_000)

    assert respuesta.status_code == 201
    assert (respuesta.json()["saldo"], respuesta.json()["saldada"]) == (0, True)
    db.refresh(deuda)
    assert deuda.saldo == 0


def test_hu14_e3_inicia_el_cierre_automatico_de_hu16(
    contador: TestClient, db: Session, deuda: Deuda, monkeypatch
):
    llamadas: list[tuple[int, int]] = []
    monkeypatch.setattr(
        servicio_abonos,
        "al_saldar_deuda",
        lambda _session, d: llamadas.append((d.id, d.saldo)),
    )

    _abonar(contador, deuda.id, valor=13_000)
    assert llamadas == []  # todavía debe
    _abonar(contador, deuda.id, valor=50_000)

    assert llamadas == [(deuda.id, 0)]


def test_hu14_e3_deuda_en_cero_ya_no_recibe_abonos(contador: TestClient, deuda: Deuda):
    _abonar(contador, deuda.id, valor=63_000)

    respuesta = _abonar(contador, deuda.id, valor=1)

    # Con HU16 la deuda en $0 ya quedó cerrada (RN08), así que el abono es un conflicto.
    assert respuesta.status_code == 409
    assert respuesta.json()["detail"] == "La deuda ya está cerrada: no recibe abonos."


# --- E4 · Abono inválido -------------------------------------------------------------------


@pytest.mark.parametrize("valor", [0, -5_000, "", None, "abc", 12.5])
def test_hu14_e4_abono_cero_negativo_o_vacio_se_rechaza(
    contador: TestClient, db: Session, deuda: Deuda, valor
):
    respuesta = _abonar(contador, deuda.id, valor=valor)

    assert respuesta.status_code == 422
    assert _mensaje(respuesta) == ("valor", "El abono debe ser mayor a $0.")
    db.refresh(deuda)
    assert deuda.saldo == 63_000
    assert db.scalar(select(func.count()).select_from(Abono)) == 0


def test_hu14_e4_abono_mayor_que_el_saldo_se_rechaza(
    contador: TestClient, db: Session, deuda: Deuda
):
    respuesta = _abonar(contador, deuda.id, valor=63_001)

    assert respuesta.status_code == 422
    assert _mensaje(respuesta) == (
        "valor",
        "El abono no puede ser mayor que el saldo pendiente ($ 63.000).",
    )
    db.refresh(deuda)
    assert deuda.saldo == 63_000


# --- Casos límite ------------------------------------------------------------------------------


def test_hu14_deuda_cerrada_no_recibe_abonos(contador: TestClient, db: Session, deuda: Deuda):
    deuda.saldo = 0
    deuda.estado = "cerrada"
    db.commit()

    respuesta = _abonar(contador, deuda.id)

    assert respuesta.status_code == 409
    assert respuesta.json()["detail"] == "La deuda ya está cerrada: no recibe abonos."


def test_hu14_deuda_inexistente(contador: TestClient):
    respuesta = _abonar(contador, 999_999)
    assert respuesta.status_code == 404
    assert respuesta.json() == {"detail": "La deuda no existe."}


def test_hu14_sin_sesion(client: TestClient, almacen, deuda: Deuda):
    assert _abonar(client, deuda.id).status_code == 401


def test_hu14_abono_no_toca_otras_deudas(
    contador: TestClient, db: Session, cliente, productos, deuda: Deuda
):
    otra = _deuda(db, cliente, [(productos[0], 1)])

    _abonar(contador, deuda.id, valor=10_000)

    db.refresh(otra)
    assert otra.saldo == 25_000


# --- Estado de cuenta y PDF (RN07) -------------------------------------------------------------


def test_hu14_estado_de_cuenta_muestra_los_abonos_y_el_saldo(
    contador: TestClient, cliente, deuda: Deuda
):
    _abonar(contador, deuda.id, valor=20_000)
    _abonar(contador, deuda.id, valor=3_000, medio="transferencia_nequi", comprobante="N-77")

    estado = contador.get(f"/api/clientes/{cliente.id}/estado-de-cuenta").json()

    (compra,) = estado["compras"]
    assert [(a["valor"], a["medio"], a["comprobante"]) for a in compra["abonos"]] == [
        (20_000, "efectivo", None),
        (3_000, "transferencia_nequi", "N-77"),
    ]
    assert compra["saldo"] == 40_000
    assert estado["saldo_total"] == 40_000


def test_hu14_pdf_muestra_los_abonos(contador: TestClient, cliente, deuda: Deuda):
    _abonar(contador, deuda.id, valor=20_000, medio="transferencia_bancolombia", comprobante="B1")
    estado = EstadoCuenta.model_validate(
        contador.get(f"/api/clientes/{cliente.id}/estado-de-cuenta").json()
    )

    contenido = generar_pdf(estado, comprimir=False)

    assert b"-$ 20.000" in contenido
    assert b"Transferencia Bancolombia" in contenido
    assert b"Sin abonos" not in contenido


# --- Inicio del Contador -------------------------------------------------------------------------


def test_hu14_inicio_suma_los_abonos_de_la_quincena(
    contador: TestClient, db: Session, deuda: Deuda
):
    _abonar(contador, deuda.id, valor=20_000)
    _abonar(contador, deuda.id, valor=5_000)
    db.add(  # de la quincena pasada: no cuenta
        Abono(
            deuda_id=deuda.id,
            valor=1_000,
            medio="efectivo",
            registrado_en=datetime.now(UTC) - timedelta(days=40),
        )
    )
    db.commit()

    datos = contador.get("/api/inicio").json()

    assert (datos["abonos_quincena"], datos["abonos_quincena_cantidad"]) == (25_000, 2)
    assert datos["quincena_desde"]


def test_hu14_inicio_sin_abonar_cuenta_desde_el_ultimo_abono(
    contador: TestClient, db: Session, cliente, productos
):
    hace_60 = datetime.now(UTC) - timedelta(days=60)
    abonada = _deuda(db, cliente, [(productos[0], 1)], creado_en=hace_60)
    abonada.creada_en = hace_60
    sin_abonar = _deuda(db, cliente, [(productos[1], 1)], creado_en=hace_60)
    sin_abonar.creada_en = hace_60
    db.add(
        Abono(
            deuda_id=abonada.id,
            valor=1_000,
            medio="efectivo",
            registrado_en=datetime.now(UTC) - timedelta(days=10),
        )
    )
    db.commit()

    datos = contador.get("/api/inicio").json()

    assert datos["deudas_antiguas"] == 1
    (antigua,) = datos["deudas_antiguas_lista"]
    assert (antigua["id"], antigua["dias"], antigua["ultimo_abono_en"]) == (sin_abonar.id, 60, None)


def test_hu14_borrar_la_demo_tambien_borra_sus_abonos(client: TestClient, db: Session, almacen):
    from backend.modelos import User
    from backend.security.passwords import hash_password

    db.add(
        User(
            document="5555555",
            name="Admin",
            role="admin",
            password_hash=hash_password("Admin12345678"),
        )
    )
    db.commit()
    client.post("/api/auth/login", json={"document": "5555555", "password": "Admin12345678"})
    client.post("/api/demo/sprint1")
    deuda_id = db.scalar(select(Deuda.id).where(Deuda.estado == "abierta"))
    assert _abonar(client, deuda_id, valor=1_000).status_code == 201

    assert client.delete("/api/demo/sprint1").status_code == 200
    assert db.scalar(select(func.count()).select_from(Abono)) == 0
