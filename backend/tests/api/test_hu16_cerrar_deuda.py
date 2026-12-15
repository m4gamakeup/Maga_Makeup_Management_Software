"""HU16 · Cerrar deuda (RN08): E1 a E6, más Inicio y la respuesta del abono.

Las deudas nacen con el punto único de HU10 (`al_cambiar_estado`) y se saldan con el endpoint de
abonos de HU14, como en la app.
"""

from datetime import UTC, datetime, timedelta

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from backend.modelos import Cliente, DetallePedido, Deuda, Pedido, Producto
from backend.servicios.cartera import al_cambiar_estado
from backend.tests.conftest import OWNER_PASSWORD

# En conftest: "Labial mate" vale $25.000 (10 en existencia) y "Polvo compacto" $38.000.


def _deuda_entregada(db: Session, cliente: Cliente, labial: Producto, cantidad: int) -> Deuda:
    """Crédito menor a $100.000 que se entrega: nace su deuda (HU10)."""
    pedido = Pedido(
        cliente_id=cliente.id,
        modalidad_pago="credito",
        estado="despachado",
        total=labial.valor_venta * cantidad,
        detalle=[DetallePedido(producto_id=labial.id, cantidad=cantidad, valor_unitario=25_000)],
    )
    db.add(pedido)
    db.commit()
    deuda = al_cambiar_estado(db, pedido, "entregado")
    db.commit()
    assert deuda is not None
    return deuda


def _deuda_con_cuota(db: Session, cliente: Cliente, labial: Producto) -> Deuda:
    """Crédito desde $100.000: su deuda nace al pagar la cuota, antes de despachar (HU04, HU10).
    5 labiales = $125.000, cuota $25.000, saldo $100.000."""
    pedido = Pedido(
        cliente_id=cliente.id,
        modalidad_pago="credito",
        estado="esperando_cuota_inicial",
        total=125_000,
        cuota_inicial=25_000,
        detalle=[DetallePedido(producto_id=labial.id, cantidad=5, valor_unitario=25_000)],
    )
    db.add(pedido)
    db.commit()
    deuda = al_cambiar_estado(db, pedido, "cuota_inicial_abonada")
    db.commit()
    assert deuda is not None and deuda.saldo == 100_000
    return deuda


def _abonar(cliente_http: TestClient, deuda_id: int, valor: int):
    respuesta = cliente_http.post(
        f"/api/deudas/{deuda_id}/abonos", json={"valor": valor, "medio": "efectivo"}
    )
    assert respuesta.status_code == 201, respuesta.text
    return respuesta.json()


def _deudores(cliente_http: TestClient) -> dict[int, int]:
    return {d["cliente"]["id"]: d["saldo"] for d in cliente_http.get("/api/deudores").json()}


# --- E1 · Cierre automático --------------------------------------------------------------------


def test_hu16_e1_saldo_en_cero_cierra_deuda_pedido_y_sale_de_deudores(
    contador: TestClient, db: Session, cliente, productos
):
    deuda = _deuda_entregada(db, cliente, productos[0], 2)  # $50.000
    assert _deudores(contador) == {cliente.id: 50_000}

    resultado = _abonar(contador, deuda.id, 50_000)

    db.refresh(deuda)
    db.refresh(deuda.pedido)
    assert (deuda.estado, deuda.saldo) == ("cerrada", 0)
    assert deuda.cerrada_en is not None
    assert deuda.pedido.estado == "cerrado"
    assert _deudores(contador) == {}
    assert resultado["saldada"] is True
    assert (resultado["deuda_cerrada"], resultado["pedido_cerrado"]) == (True, True)
    assert (resultado["pedido_id"], resultado["saldo_cliente"]) == (deuda.pedido_id, 0)


def test_hu16_e1_varios_abonos_hasta_cero_tambien_cierran(
    contador: TestClient, db: Session, cliente, productos
):
    deuda = _deuda_entregada(db, cliente, productos[0], 2)

    _abonar(contador, deuda.id, 20_000)
    _abonar(contador, deuda.id, 30_000)

    db.refresh(deuda)
    assert deuda.estado == "cerrada"


# --- E2 · Cliente con otra deuda abierta -------------------------------------------------------


def test_hu16_e2_cierra_una_deuda_y_sigue_en_la_lista_con_las_demas(
    contador: TestClient, db: Session, cliente, productos
):
    primera = _deuda_entregada(db, cliente, productos[0], 1)  # $25.000
    segunda = _deuda_entregada(db, cliente, productos[0], 3)  # $75.000
    assert _deudores(contador) == {cliente.id: 100_000}

    resultado = _abonar(contador, primera.id, 25_000)

    db.refresh(primera)
    db.refresh(segunda)
    assert (primera.estado, primera.pedido.estado) == ("cerrada", "cerrado")
    assert (segunda.estado, segunda.pedido.estado, segunda.saldo) == (
        "abierta",
        "entregado",
        75_000,
    )
    assert _deudores(contador) == {cliente.id: 75_000}
    assert (resultado["deuda_cerrada"], resultado["saldo_cliente"]) == (True, 75_000)


# --- E3 · Saldo pendiente ----------------------------------------------------------------------


def test_hu16_e3_abono_que_deja_saldo_no_cierra_la_deuda(
    contador: TestClient, db: Session, cliente, productos
):
    deuda = _deuda_entregada(db, cliente, productos[0], 2)

    resultado = _abonar(contador, deuda.id, 30_000)

    db.refresh(deuda)
    assert (deuda.estado, deuda.saldo, deuda.cerrada_en) == ("abierta", 20_000, None)
    assert deuda.pedido.estado == "entregado"
    assert _deudores(contador) == {cliente.id: 20_000}
    assert (resultado["saldada"], resultado["deuda_cerrada"], resultado["pedido_cerrado"]) == (
        False,
        False,
        False,
    )


# --- E4 · Nueva deuda --------------------------------------------------------------------------


def test_hu16_e4_cliente_retirado_vuelve_a_la_lista_con_una_deuda_nueva(
    contador: TestClient, db: Session, cliente, productos
):
    vieja = _deuda_entregada(db, cliente, productos[0], 1)
    _abonar(contador, vieja.id, 25_000)
    assert _deudores(contador) == {}

    _deuda_entregada(db, cliente, productos[0], 2)

    assert _deudores(contador) == {cliente.id: 50_000}
    db.refresh(vieja)
    assert vieja.estado == "cerrada"  # la deuda cerrada no se reabre


# --- E5 · Pagada antes de la entrega ----------------------------------------------------------


def test_hu16_e5_deuda_pagada_antes_de_entregar_no_cierra_el_pedido(
    contador: TestClient, db: Session, cliente, productos
):
    deuda = _deuda_con_cuota(db, cliente, productos[0])

    resultado = _abonar(contador, deuda.id, 100_000)

    db.refresh(deuda)
    assert deuda.estado == "cerrada"
    assert deuda.pedido.estado == "cuota_inicial_abonada"
    assert (resultado["deuda_cerrada"], resultado["pedido_cerrado"]) == (True, False)
    assert _deudores(contador) == {}


def test_hu16_e5_al_entregar_un_pedido_ya_pagado_pasa_a_cerrado(
    contador: TestClient, db: Session, cliente, productos
):
    deuda = _deuda_con_cuota(db, cliente, productos[0])
    _abonar(contador, deuda.id, 100_000)
    deuda.pedido.estado = "despachado"  # HU08 lo despachó (fuera de esta HU)
    db.commit()

    login = contador.post(
        "/api/auth/login", json={"document": "1020304050", "password": OWNER_PASSWORD}
    )
    assert login.status_code == 200
    respuesta = contador.post(f"/api/pedidos/{deuda.pedido_id}/entregar")

    assert respuesta.status_code == 200, respuesta.text
    db.refresh(deuda.pedido)
    assert deuda.pedido.estado == "cerrado"
    assert deuda.pedido.entregado_en is not None


def test_hu16_e5_entregar_con_deuda_abierta_queda_entregado(db: Session, cliente, productos):
    deuda = _deuda_con_cuota(db, cliente, productos[0])
    deuda.pedido.estado = "despachado"
    db.commit()

    al_cambiar_estado(db, deuda.pedido, "entregado")
    db.commit()

    assert deuda.pedido.estado == "entregado"


# --- E6 · Historial ----------------------------------------------------------------------------


def test_hu16_e6_estado_de_cuenta_muestra_la_deuda_cerrada_con_su_fecha(
    contador: TestClient, db: Session, cliente, productos
):
    deuda = _deuda_entregada(db, cliente, productos[0], 2)
    _abonar(contador, deuda.id, 50_000)

    estado = contador.get(f"/api/clientes/{cliente.id}/estado-de-cuenta").json()

    (compra,) = estado["compras"]
    assert (compra["estado"], compra["saldo"]) == ("cerrada", 0)
    assert compra["cerrada_en"] is not None
    assert [a["valor"] for a in compra["abonos"]] == [50_000]
    assert (estado["situacion"], estado["saldo_total"]) == ("al_dia", 0)


def test_hu16_e6_deuda_cerrada_no_recibe_mas_abonos(
    contador: TestClient, db: Session, cliente, productos
):
    deuda = _deuda_entregada(db, cliente, productos[0], 1)
    _abonar(contador, deuda.id, 25_000)

    respuesta = contador.post(
        f"/api/deudas/{deuda.id}/abonos", json={"valor": 1_000, "medio": "efectivo"}
    )

    assert respuesta.status_code == 409
    assert respuesta.json()["detail"] == "La deuda ya está cerrada: no recibe abonos."


def test_hu16_e6_lista_de_deudas_cerradas(contador: TestClient, db: Session, cliente, productos):
    deuda = _deuda_entregada(db, cliente, productos[0], 1)
    _abonar(contador, deuda.id, 25_000)

    cerradas = contador.get("/api/deudas", params={"estado": "cerrada"}).json()

    assert [(d["id"], d["pedido_estado"]) for d in cerradas] == [(deuda.id, "cerrado")]


# --- Inicio del Contador -----------------------------------------------------------------------


def test_hu16_inicio_cuenta_las_deudas_cerradas_de_la_quincena(
    contador: TestClient, db: Session, cliente, productos
):
    una = _deuda_entregada(db, cliente, productos[0], 1)
    otra = _deuda_entregada(db, cliente, productos[0], 2)
    _abonar(contador, una.id, 25_000)
    _abonar(contador, otra.id, 50_000)
    # Una cerrada en una quincena pasada no cuenta.
    vieja = _deuda_entregada(db, cliente, productos[0], 1)
    vieja.saldo = 0
    vieja.estado = "cerrada"
    vieja.cerrada_en = datetime.now(UTC) - timedelta(days=40)
    db.commit()

    datos = contador.get("/api/inicio").json()

    assert datos["deudas_cerradas_quincena"] == 2


def test_hu16_inicio_sin_deudas_cerradas(contador: TestClient, db: Session, cliente, productos):
    _deuda_entregada(db, cliente, productos[0], 1)

    assert contador.get("/api/inicio").json()["deudas_cerradas_quincena"] == 0
