"""HU04 · Registrar cuota inicial: E1 a E5, más corregir la cuota antes de pagarla, fecha futura
y que el pago genere la deuda por el saldo (HU10) en la misma transacción."""

from datetime import date, datetime, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from backend.modelos import Cliente, DetallePedido, Deuda, Pago, Pedido, Producto
from backend.servicios.estado_cuenta_pdf import HORA_COLOMBIA

# En conftest: "Labial mate" vale $25.000 (10 en existencia) y "Polvo compacto" $38.000.

MENSAJE_RANGO = "La cuota inicial debe estar entre $10.000 y $100.000"


def _hoy() -> date:
    return datetime.now(HORA_COLOMBIA).date()


def _pedido(
    db: Session,
    cliente: Cliente,
    producto: Producto,
    cantidad: int = 4,
    modalidad_pago: str = "credito",
    estado: str = "cuota_inicial_por_fijar",
    cuota_inicial: int | None = None,
) -> Pedido:
    pedido = Pedido(
        cliente_id=cliente.id,
        modalidad_pago=modalidad_pago,
        estado=estado,
        estado_pago="pendiente_de_pago" if modalidad_pago == "contado" else None,
        total=producto.valor_venta * cantidad,
        cuota_inicial=cuota_inicial,
        detalle=[
            DetallePedido(
                producto_id=producto.id, cantidad=cantidad, valor_unitario=producto.valor_venta
            )
        ],
    )
    db.add(pedido)
    db.commit()
    db.refresh(pedido)
    return pedido


def _pago(valor: int, medio: str = "efectivo", **extra) -> dict:
    return {"valor": valor, "fecha": _hoy().isoformat(), "medio": medio, **extra}


def _error(respuesta, campo: str) -> str:
    assert respuesta.status_code == 422, respuesta.text
    errores = {e["loc"][-1]: e["msg"] for e in respuesta.json()["detail"]}
    return errores[campo]


def _cuantos(db: Session, modelo) -> int:
    return db.scalar(select(func.count()).select_from(modelo))


# --- E1 · Cuota inicial dentro del rango --------------------------------------------------


@pytest.mark.parametrize("cuota", [10_000, 50_000, 100_000])
def test_hu04_e1_cuota_en_rango_al_registrar_queda_esperando_cuota(
    duena: TestClient, cliente, productos, cuota
):
    labial, _ = productos
    respuesta = duena.post(
        "/api/pedidos",
        json={
            "cliente_id": cliente.id,
            "modalidad_pago": "credito",
            "lineas": [{"producto_id": labial.id, "cantidad": 4}],  # $100.000
            "cuota_inicial": cuota,
        },
    )

    assert respuesta.status_code == 201, respuesta.text
    pedido = respuesta.json()
    assert pedido["estado"] == "esperando_cuota_inicial"
    assert pedido["cuota_inicial"] == cuota


def test_hu04_e1_sin_cuota_al_registrar_queda_por_fijar(duena: TestClient, cliente, productos):
    labial, _ = productos
    respuesta = duena.post(
        "/api/pedidos",
        json={
            "cliente_id": cliente.id,
            "modalidad_pago": "credito",
            "lineas": [{"producto_id": labial.id, "cantidad": 4}],
            "cuota_inicial": None,
        },
    )

    assert respuesta.status_code == 201
    assert respuesta.json()["estado"] == "cuota_inicial_por_fijar"
    assert respuesta.json()["cuota_inicial"] is None


def test_hu04_e1_fijar_cuota_despues_pasa_a_esperando_cuota(
    duena: TestClient, db: Session, cliente, productos
):
    pedido = _pedido(db, cliente, productos[0])

    respuesta = duena.put(f"/api/pedidos/{pedido.id}/cuota-inicial", json={"cuota_inicial": 30_000})

    assert respuesta.status_code == 200, respuesta.text
    assert respuesta.json()["estado"] == "esperando_cuota_inicial"
    assert respuesta.json()["cuota_inicial"] == 30_000
    db.refresh(pedido)
    assert (pedido.estado, pedido.cuota_inicial) == ("esperando_cuota_inicial", 30_000)
    # Fijar la cuota no crea deuda: nace al pagarla (HU10).
    assert _cuantos(db, Deuda) == 0


def test_hu04_e1_cuota_se_puede_corregir_mientras_no_se_pague(
    duena: TestClient, db: Session, cliente, productos
):
    pedido = _pedido(
        db, cliente, productos[0], estado="esperando_cuota_inicial", cuota_inicial=30_000
    )

    respuesta = duena.put(f"/api/pedidos/{pedido.id}/cuota-inicial", json={"cuota_inicial": 45_000})

    assert respuesta.status_code == 200
    assert respuesta.json()["cuota_inicial"] == 45_000


def test_hu04_e1_cuota_pagada_ya_no_se_cambia(duena: TestClient, db: Session, cliente, productos):
    pedido = _pedido(
        db, cliente, productos[0], estado="cuota_inicial_abonada", cuota_inicial=30_000
    )

    respuesta = duena.put(f"/api/pedidos/{pedido.id}/cuota-inicial", json={"cuota_inicial": 45_000})

    assert respuesta.status_code == 409
    assert "ya se pagó" in respuesta.json()["detail"]


def test_hu04_e1_pedido_que_no_requiere_cuota_no_la_recibe(
    duena: TestClient, db: Session, cliente, productos
):
    labial, _ = productos
    al_registrar = duena.post(
        "/api/pedidos",
        json={
            "cliente_id": cliente.id,
            "modalidad_pago": "credito",
            "lineas": [{"producto_id": labial.id, "cantidad": 1}],  # $25.000
            "cuota_inicial": 10_000,
        },
    )
    assert "no requiere cuota inicial" in _error(al_registrar, "cuota_inicial")

    contado = _pedido(db, cliente, labial, modalidad_pago="contado", estado="registrado")
    despues = duena.put(f"/api/pedidos/{contado.id}/cuota-inicial", json={"cuota_inicial": 20_000})
    assert despues.status_code == 409


# --- E2 · Cuota inicial fuera del rango ---------------------------------------------------


@pytest.mark.parametrize("cuota", [9_999, 100_001, 0, -5_000])
def test_hu04_e2_cuota_fuera_de_rango_no_se_guarda(
    duena: TestClient, db: Session, cliente, productos, cuota
):
    labial, _ = productos
    al_registrar = duena.post(
        "/api/pedidos",
        json={
            "cliente_id": cliente.id,
            "modalidad_pago": "credito",
            "lineas": [{"producto_id": labial.id, "cantidad": 4}],
            "cuota_inicial": cuota,
        },
    )
    assert _error(al_registrar, "cuota_inicial") == MENSAJE_RANGO
    assert _cuantos(db, Pedido) == 0

    pedido = _pedido(db, cliente, labial)
    despues = duena.put(f"/api/pedidos/{pedido.id}/cuota-inicial", json={"cuota_inicial": cuota})
    assert _error(despues, "cuota_inicial") == MENSAJE_RANGO
    db.refresh(pedido)
    assert (pedido.estado, pedido.cuota_inicial) == ("cuota_inicial_por_fijar", None)


def test_hu04_e2_cuota_vacia_al_fijarla_pide_el_valor(
    duena: TestClient, db: Session, cliente, productos
):
    pedido = _pedido(db, cliente, productos[0])

    respuesta = duena.put(f"/api/pedidos/{pedido.id}/cuota-inicial", json={"cuota_inicial": ""})

    assert _error(respuesta, "cuota_inicial") == "Escribe el valor de la cuota inicial."


# --- E3 · Pago de la cuota inicial --------------------------------------------------------


def test_hu04_e3_pago_completo_abona_la_cuota_y_genera_la_deuda(
    duena: TestClient, db: Session, cliente, productos
):
    labial, _ = productos
    pedido = _pedido(
        db, cliente, labial, cantidad=6, estado="esperando_cuota_inicial", cuota_inicial=40_000
    )  # total $150.000

    respuesta = duena.post(f"/api/pedidos/{pedido.id}/pago-cuota-inicial", json=_pago(40_000))

    assert respuesta.status_code == 201, respuesta.text
    cuerpo = respuesta.json()
    assert cuerpo["pedido"]["estado"] == "cuota_inicial_abonada"
    assert cuerpo["pago"]["valor"] == 40_000
    assert cuerpo["pago"]["medio"] == "efectivo"
    assert cuerpo["pago"]["comprobante"] is None
    # Se descuenta la cuota del valor por pagar: la deuda nace por el saldo (HU10).
    assert cuerpo["saldo_deuda"] == 110_000
    deuda = db.scalar(select(Deuda).where(Deuda.pedido_id == pedido.id))
    assert deuda is not None
    assert (deuda.valor_total, deuda.cuota_inicial, deuda.saldo) == (150_000, 40_000, 110_000)
    pago = db.scalar(select(Pago).where(Pago.pedido_id == pedido.id))
    assert (pago.tipo, pago.valor, pago.registrado_por) == ("cuota_inicial", 40_000, 1)


def test_hu04_e3_pago_con_fecha_anterior_queda_con_esa_fecha(
    duena: TestClient, db: Session, cliente, productos
):
    pedido = _pedido(
        db, cliente, productos[0], estado="esperando_cuota_inicial", cuota_inicial=20_000
    )
    ayer = _hoy() - timedelta(days=1)

    respuesta = duena.post(
        f"/api/pedidos/{pedido.id}/pago-cuota-inicial",
        json={"valor": 20_000, "fecha": ayer.isoformat(), "medio": "efectivo"},
    )

    assert respuesta.status_code == 201
    fecha = datetime.fromisoformat(respuesta.json()["pago"]["fecha"]).astimezone(HORA_COLOMBIA)
    assert fecha.date() == ayer


def test_hu04_e3_fecha_futura_no_se_acepta(duena: TestClient, db: Session, cliente, productos):
    pedido = _pedido(
        db, cliente, productos[0], estado="esperando_cuota_inicial", cuota_inicial=20_000
    )
    manana = _hoy() + timedelta(days=1)

    respuesta = duena.post(
        f"/api/pedidos/{pedido.id}/pago-cuota-inicial",
        json={"valor": 20_000, "fecha": manana.isoformat(), "medio": "efectivo"},
    )

    assert _error(respuesta, "fecha") == "La fecha del pago no puede ser posterior a hoy."
    assert _cuantos(db, Pago) == 0


def test_hu04_e3_cuota_igual_al_total_no_deja_deuda(
    duena: TestClient, db: Session, cliente, productos
):
    pedido = _pedido(
        db, cliente, productos[0], estado="esperando_cuota_inicial", cuota_inicial=100_000
    )

    respuesta = duena.post(f"/api/pedidos/{pedido.id}/pago-cuota-inicial", json=_pago(100_000))

    assert respuesta.status_code == 201
    assert respuesta.json()["saldo_deuda"] == 0
    assert respuesta.json()["pedido"]["estado"] == "cuota_inicial_abonada"
    assert _cuantos(db, Deuda) == 0


def test_hu04_e3_solo_se_paga_un_pedido_esperando_cuota(
    duena: TestClient, db: Session, cliente, productos
):
    por_fijar = _pedido(db, cliente, productos[0])
    abonado = _pedido(
        db, cliente, productos[0], estado="cuota_inicial_abonada", cuota_inicial=20_000
    )

    for pedido in (por_fijar, abonado):
        respuesta = duena.post(f"/api/pedidos/{pedido.id}/pago-cuota-inicial", json=_pago(20_000))
        assert respuesta.status_code == 409
    assert _cuantos(db, Pago) == 0


def test_hu04_e3_pedido_que_no_existe(duena: TestClient):
    assert duena.post("/api/pedidos/999/pago-cuota-inicial", json=_pago(20_000)).status_code == 404
    assert (
        duena.put("/api/pedidos/999/cuota-inicial", json={"cuota_inicial": 20_000}).status_code
        == 404
    )


def test_hu04_e3_requiere_sesion(client: TestClient, db: Session, cliente, productos):
    pedido = _pedido(
        db, cliente, productos[0], estado="esperando_cuota_inicial", cuota_inicial=20_000
    )

    respuesta = client.post(f"/api/pedidos/{pedido.id}/pago-cuota-inicial", json=_pago(20_000))

    assert respuesta.status_code == 401


# --- E4 · Pago incompleto -----------------------------------------------------------------


@pytest.mark.parametrize("valor", [19_999, 10_000, 25_000])
def test_hu04_e4_pago_distinto_a_la_cuota_no_se_registra(
    duena: TestClient, db: Session, cliente, productos, valor
):
    pedido = _pedido(
        db, cliente, productos[0], estado="esperando_cuota_inicial", cuota_inicial=20_000
    )

    respuesta = duena.post(f"/api/pedidos/{pedido.id}/pago-cuota-inicial", json=_pago(valor))

    assert _error(respuesta, "valor") == (
        "La cuota inicial se paga en un solo pago por su valor completo ($20.000)."
    )
    db.refresh(pedido)
    assert pedido.estado == "esperando_cuota_inicial"
    assert _cuantos(db, Pago) == 0
    assert _cuantos(db, Deuda) == 0


# --- E5 · Pago por transferencia ----------------------------------------------------------


@pytest.mark.parametrize("medio", ["transferencia_bancolombia", "transferencia_nequi"])
def test_hu04_e5_transferencia_pide_comprobante(
    duena: TestClient, db: Session, cliente, productos, medio
):
    pedido = _pedido(
        db, cliente, productos[0], estado="esperando_cuota_inicial", cuota_inicial=20_000
    )

    sin = duena.post(
        f"/api/pedidos/{pedido.id}/pago-cuota-inicial", json=_pago(20_000, medio, comprobante="  ")
    )
    assert _error(sin, "comprobante") == "Escribe el número de comprobante de la transferencia."
    assert _cuantos(db, Pago) == 0

    con = duena.post(
        f"/api/pedidos/{pedido.id}/pago-cuota-inicial",
        json=_pago(20_000, medio, comprobante=" 000123456 "),
    )
    assert con.status_code == 201, con.text
    assert con.json()["pago"]["comprobante"] == "000123456"
    assert con.json()["pago"]["medio"] == medio


def test_hu04_e5_medio_de_pago_invalido(duena: TestClient, db: Session, cliente, productos):
    pedido = _pedido(
        db, cliente, productos[0], estado="esperando_cuota_inicial", cuota_inicial=20_000
    )

    respuesta = duena.post(
        f"/api/pedidos/{pedido.id}/pago-cuota-inicial", json=_pago(20_000, "tarjeta")
    )

    assert _error(respuesta, "medio") == "Elige el medio de pago: efectivo, Bancolombia o Nequi."


def test_hu04_e5_efectivo_no_guarda_comprobante(duena: TestClient, db: Session, cliente, productos):
    pedido = _pedido(
        db, cliente, productos[0], estado="esperando_cuota_inicial", cuota_inicial=20_000
    )

    respuesta = duena.post(
        f"/api/pedidos/{pedido.id}/pago-cuota-inicial", json=_pago(20_000, comprobante="123")
    )

    assert respuesta.status_code == 201
    assert respuesta.json()["pago"]["comprobante"] is None


def test_hu04_lista_de_pedidos_trae_la_cuota(duena: TestClient, db: Session, cliente, productos):
    _pedido(db, cliente, productos[0], estado="esperando_cuota_inicial", cuota_inicial=20_000)

    fila = duena.get("/api/pedidos").json()[0]

    assert fila["cuota_inicial"] == 20_000
