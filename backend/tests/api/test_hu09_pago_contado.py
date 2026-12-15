"""HU09 · Registrar pago de contado: E1 a E3, más pago inexacto, fecha futura, pedido ya pagado,
pedido a crédito y envío incluido en el valor (RN03)."""

from datetime import date, datetime, timedelta

from fastapi.testclient import TestClient
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from backend.modelos import Cliente, DetallePedido, Pago, Pedido, Producto
from backend.servicios.estado_cuenta_pdf import HORA_COLOMBIA

# En conftest: "Labial mate" vale $25.000 (10 en existencia).


def _hoy() -> date:
    return datetime.now(HORA_COLOMBIA).date()


def _pedido_contado(
    db: Session,
    cliente: Cliente,
    producto: Producto,
    cantidad: int = 2,
    costo_envio: int | None = None,
    modalidad_pago: str = "contado",
) -> Pedido:
    pedido = Pedido(
        cliente_id=cliente.id,
        modalidad_pago=modalidad_pago,
        estado="registrado",
        estado_pago="pendiente_de_pago" if modalidad_pago == "contado" else None,
        total=producto.valor_venta * cantidad,
        costo_envio=costo_envio,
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


def _pagos(db: Session) -> int:
    return db.scalar(select(func.count()).select_from(Pago))


def _en_lista(duena: TestClient, pedido_id: int) -> dict:
    return next(p for p in duena.get("/api/pedidos").json() if p["id"] == pedido_id)


def test_hu09_e1_pedido_de_contado_nace_pendiente_de_pago(duena: TestClient, cliente, productos):
    labial, _ = productos
    respuesta = duena.post(
        "/api/pedidos",
        json={
            "cliente_id": cliente.id,
            "modalidad_pago": "contado",
            "lineas": [{"producto_id": labial.id, "cantidad": 2}],
        },
    )
    assert respuesta.status_code == 201, respuesta.text
    pedido = respuesta.json()
    assert pedido["estado_pago"] == "pendiente_de_pago"
    # Sigue sin pagar al consultarlo: nada lo marca como pagado solo.
    en_lista = _en_lista(duena, pedido["id"])
    assert en_lista["estado_pago"] == "pendiente_de_pago"
    assert en_lista["valor_pago_contado"] == 50_000


def test_hu09_e2_registrar_pago_marca_el_pedido_pagado(
    duena: TestClient, db: Session, cliente, productos
):
    labial, _ = productos
    pedido = _pedido_contado(db, cliente, labial)
    respuesta = duena.post(f"/api/pedidos/{pedido.id}/pago-contado", json=_pago(50_000))
    assert respuesta.status_code == 201, respuesta.text
    cuerpo = respuesta.json()
    assert cuerpo["pedido"]["estado_pago"] == "pagado"
    assert cuerpo["pago"]["tipo"] == "contado"
    assert cuerpo["pago"]["medio"] == "efectivo"
    assert cuerpo["pago"]["comprobante"] is None
    assert _pagos(db) == 1
    assert _en_lista(duena, pedido.id)["valor_pago_contado"] is None


def test_hu09_e3_transferencia_sin_comprobante_no_se_guarda(
    duena: TestClient, db: Session, cliente, productos
):
    labial, _ = productos
    pedido = _pedido_contado(db, cliente, labial)
    respuesta = duena.post(
        f"/api/pedidos/{pedido.id}/pago-contado", json=_pago(50_000, "transferencia_nequi")
    )
    assert _error(respuesta, "comprobante") == (
        "Escribe el número de comprobante de la transferencia."
    )
    assert _pagos(db) == 0
    db.refresh(pedido)
    assert pedido.estado_pago == "pendiente_de_pago"


def test_hu09_e3_transferencia_con_comprobante_queda_pagado(
    duena: TestClient, db: Session, cliente, productos
):
    labial, _ = productos
    pedido = _pedido_contado(db, cliente, labial)
    respuesta = duena.post(
        f"/api/pedidos/{pedido.id}/pago-contado",
        json=_pago(50_000, "transferencia_bancolombia", comprobante=" 778899 "),
    )
    assert respuesta.status_code == 201, respuesta.text
    assert respuesta.json()["pago"]["comprobante"] == "778899"


def test_hu09_pago_inexacto_se_rechaza(duena: TestClient, db: Session, cliente, productos):
    labial, _ = productos
    pedido = _pedido_contado(db, cliente, labial)
    for valor in (40_000, 60_000):
        respuesta = duena.post(f"/api/pedidos/{pedido.id}/pago-contado", json=_pago(valor))
        assert _error(respuesta, "valor") == (
            "El pago de contado debe ser por el valor exacto del pedido ($50.000)."
        )
    assert _pagos(db) == 0


def test_hu09_envio_del_cliente_se_suma_al_valor(
    duena: TestClient, db: Session, cliente, productos
):
    labial, _ = productos
    # 1 unidad: el envío lo paga el cliente (RN03).
    pedido = _pedido_contado(db, cliente, labial, cantidad=1, costo_envio=8_000)
    assert _en_lista(duena, pedido.id)["valor_pago_contado"] == 33_000
    respuesta = duena.post(f"/api/pedidos/{pedido.id}/pago-contado", json=_pago(25_000))
    assert respuesta.status_code == 422
    respuesta = duena.post(f"/api/pedidos/{pedido.id}/pago-contado", json=_pago(33_000))
    assert respuesta.status_code == 201, respuesta.text


def test_hu09_fecha_futura_se_rechaza(duena: TestClient, db: Session, cliente, productos):
    labial, _ = productos
    pedido = _pedido_contado(db, cliente, labial)
    datos = _pago(50_000) | {"fecha": (_hoy() + timedelta(days=1)).isoformat()}
    respuesta = duena.post(f"/api/pedidos/{pedido.id}/pago-contado", json=datos)
    assert _error(respuesta, "fecha") == "La fecha del pago no puede ser posterior a hoy."


def test_hu09_pedido_ya_pagado_da_conflicto(duena: TestClient, db: Session, cliente, productos):
    labial, _ = productos
    pedido = _pedido_contado(db, cliente, labial)
    assert (
        duena.post(f"/api/pedidos/{pedido.id}/pago-contado", json=_pago(50_000)).status_code == 201
    )
    respuesta = duena.post(f"/api/pedidos/{pedido.id}/pago-contado", json=_pago(50_000))
    assert respuesta.status_code == 409
    assert _pagos(db) == 1


def test_hu09_pedido_a_credito_da_conflicto(duena: TestClient, db: Session, cliente, productos):
    labial, _ = productos
    pedido = _pedido_contado(db, cliente, labial, modalidad_pago="credito")
    respuesta = duena.post(f"/api/pedidos/{pedido.id}/pago-contado", json=_pago(50_000))
    assert respuesta.status_code == 409
    assert _pagos(db) == 0


def test_hu09_pedido_inexistente_da_404(duena: TestClient):
    assert duena.post("/api/pedidos/999/pago-contado", json=_pago(50_000)).status_code == 404


def test_hu09_requiere_sesion(client: TestClient):
    assert client.post("/api/pedidos/1/pago-contado", json=_pago(50_000)).status_code == 401
