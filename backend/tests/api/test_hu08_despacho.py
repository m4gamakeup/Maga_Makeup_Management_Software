"""HU08 · Verificar despacho: E1 a E5, más la entrega (que dispara HU10), permisos e Inicio.

En conftest: "Labial mate" vale $25.000 con 10 unidades; "Polvo compacto" $38.000 con 0.
"""

from datetime import UTC, datetime, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.modelos import Cliente, DetallePedido, Deuda, Pedido, Producto
from backend.servicios.cartera import al_cambiar_estado

MANANA = (datetime.now(UTC) + timedelta(days=1)).replace(microsecond=0)


def _pedido(
    db: Session,
    cliente: Cliente,
    lineas: list[tuple[Producto, int]],
    modalidad_pago: str = "credito",
    estado: str = "registrado",
    estado_pago: str | None = None,
    cuota_inicial: int | None = None,
    **entrega,
) -> Pedido:
    pedido = Pedido(
        cliente_id=cliente.id,
        modalidad_pago=modalidad_pago,
        estado=estado,
        estado_pago=estado_pago,
        total=sum(p.valor_venta * c for p, c in lineas),
        cuota_inicial=cuota_inicial,
        detalle=[
            DetallePedido(producto_id=p.id, cantidad=c, valor_unitario=p.valor_venta)
            for p, c in lineas
        ],
        **entrega,
    )
    db.add(pedido)
    db.commit()
    db.refresh(pedido)
    return pedido


def _domicilio(costo: int = 8_000) -> dict:
    return {
        "modalidad_entrega": "domicilio",
        "direccion_entrega": "CC Monterrey, local 214",
        "fecha_entrega_acordada": MANANA,
        "costo_envio": costo,
    }


def _bodega() -> dict:
    return {"modalidad_entrega": "bodega", "fecha_entrega_acordada": MANANA}


@pytest.fixture
def labial(productos) -> Producto:
    return productos[0]


@pytest.fixture
def polvo(productos) -> Producto:
    return productos[1]


def _caro(db: Session) -> Producto:
    producto = Producto(
        nombre="Paleta profesional",
        marca="Marca C",
        precio_compra=60_000,
        valor_venta=120_000,
        existencia=3,
        imagen_ruta="paleta.png",
    )
    db.add(producto)
    db.commit()
    return producto


def _verificacion(cliente_http: TestClient, pedido_id: int) -> dict:
    return cliente_http.get(f"/api/pedidos/{pedido_id}/despacho").json()


# --- E1 · Entrega a domicilio ------------------------------------------------------------------


def test_hu08_e1_domicilio_muestra_direccion_fecha_y_envio_y_se_despacha(
    duena: TestClient, db: Session, cliente, labial
):
    pedido = _pedido(db, cliente, [(labial, 1)], **_domicilio(8_000))

    revision = _verificacion(duena, pedido.id)
    assert revision["puede_despachar"] is True
    assert revision["accion"] == "despachar"
    assert (revision["costo_envio"], revision["envio_cliente"]) == (8_000, 8_000)  # RN03: 1 unidad

    detalle = duena.get(f"/api/pedidos/{pedido.id}").json()
    assert detalle["direccion_entrega"] == "CC Monterrey, local 214"
    assert detalle["fecha_entrega_acordada"] is not None

    respuesta = duena.post(f"/api/pedidos/{pedido.id}/despachar")

    assert respuesta.status_code == 200
    assert respuesta.json()["estado"] == "despachado"
    assert respuesta.json()["despachado_en"] is not None
    db.refresh(labial)
    assert labial.existencia == 9  # se descuenta al despachar


def test_hu08_e1_asignar_repartidor(duena: TestClient, db: Session, cliente, labial):
    pedido = _pedido(db, cliente, [(labial, 2)])

    respuesta = duena.put(
        f"/api/pedidos/{pedido.id}/entrega",
        json={
            "modalidad_entrega": "domicilio",
            "direccion_entrega": " CC Monterrey, local 214 ",
            "fecha_entrega_acordada": MANANA.isoformat(),
            "costo_envio": 8_000,
            "repartidor_nombre": "  Carlos Mesa ",
            "repartidor_telefono": "+57 310 555 0000",
        },
    )

    assert respuesta.status_code == 200
    cuerpo = respuesta.json()
    assert (cuerpo["repartidor_nombre"], cuerpo["repartidor_telefono"]) == (
        "Carlos Mesa",
        "3105550000",
    )
    assert cuerpo["direccion_entrega"] == "CC Monterrey, local 214"
    # Con 2 unidades el envío lo asume la Dueña (RN03).
    assert _verificacion(duena, pedido.id)["envio_cliente"] == 0


def test_hu08_e1_credito_desde_100000_suma_el_envio_a_la_deuda(
    duena: TestClient, db: Session, cliente
):
    paleta = _caro(db)
    pedido = _pedido(
        db, cliente, [(paleta, 1)], estado="esperando_cuota_inicial", cuota_inicial=30_000
    )
    deuda = al_cambiar_estado(db, pedido, "cuota_inicial_abonada")  # lo hará HU04
    db.commit()
    assert deuda.saldo == 90_000
    duena.put(
        f"/api/pedidos/{pedido.id}/entrega",
        json={**_domicilio(8_000), "fecha_entrega_acordada": MANANA.isoformat()},
    )

    assert duena.post(f"/api/pedidos/{pedido.id}/despachar").status_code == 200

    db.refresh(deuda)
    assert (deuda.costo_envio, deuda.saldo) == (8_000, 98_000)


# --- E2 · Recoge en bodega --------------------------------------------------------------------


def test_hu08_e2_bodega_no_cobra_envio_y_queda_listo_para_recoger(
    duena: TestClient, db: Session, cliente, labial
):
    pedido = _pedido(db, cliente, [(labial, 1)], **_bodega(), costo_envio=5_000)

    revision = _verificacion(duena, pedido.id)
    assert revision["accion"] == "listo_para_recoger"
    assert (revision["costo_envio"], revision["envio_cliente"]) == (0, 0)

    respuesta = duena.post(f"/api/pedidos/{pedido.id}/despachar")

    assert respuesta.status_code == 200
    assert (respuesta.json()["estado"], respuesta.json()["costo_envio"]) == (
        "listo_para_recoger",
        0,
    )


def test_hu08_e2_guardar_bodega_borra_direccion_y_envio(
    duena: TestClient, db: Session, cliente, labial
):
    pedido = _pedido(db, cliente, [(labial, 1)], **_domicilio())

    cuerpo = duena.put(
        f"/api/pedidos/{pedido.id}/entrega",
        json={
            "modalidad_entrega": "bodega",
            "direccion_entrega": "no aplica",
            "costo_envio": 9_000,
            "fecha_entrega_acordada": MANANA.isoformat(),
        },
    ).json()

    assert (cuerpo["direccion_entrega"], cuerpo["costo_envio"]) == (None, 0)


# --- E3 · Pago pendiente -----------------------------------------------------------------------


def test_hu08_e3_contado_sin_pago_no_se_despacha(duena: TestClient, db: Session, cliente, labial):
    pedido = _pedido(
        db,
        cliente,
        [(labial, 1)],
        modalidad_pago="contado",
        estado_pago="pendiente_de_pago",
        **_bodega(),
    )

    assert (
        _verificacion(duena, pedido.id)["pago_pendiente"] == "Falta confirmar el pago de contado."
    )
    respuesta = duena.post(f"/api/pedidos/{pedido.id}/despachar")

    assert respuesta.status_code == 409
    assert respuesta.json() == {"detail": "Falta confirmar el pago de contado.", "campo": "pago"}
    db.refresh(labial)
    assert labial.existencia == 10


def test_hu08_e3_contado_pagado_si_se_despacha(duena: TestClient, db: Session, cliente, labial):
    pedido = _pedido(
        db, cliente, [(labial, 1)], modalidad_pago="contado", estado_pago="pagado", **_bodega()
    )
    assert duena.post(f"/api/pedidos/{pedido.id}/despachar").status_code == 200


@pytest.mark.parametrize("estado", ["cuota_inicial_por_fijar", "esperando_cuota_inicial"])
def test_hu08_e3_credito_desde_100000_sin_cuota_abonada_no_se_despacha(
    duena: TestClient, db: Session, cliente, estado: str
):
    pedido = _pedido(db, cliente, [(_caro(db), 1)], estado=estado, **_bodega())

    respuesta = duena.post(f"/api/pedidos/{pedido.id}/despachar")

    assert respuesta.status_code == 409
    assert respuesta.json()["detail"] == "Falta abonar la cuota inicial."
    assert _verificacion(duena, pedido.id)["puede_despachar"] is False


def test_hu08_e3_cuota_abonada_o_autorizado_si_se_despacha(duena: TestClient, db: Session, cliente):
    paleta = _caro(db)
    for estado in ("cuota_inicial_abonada", "autorizado"):
        pedido = _pedido(
            db, cliente, [(paleta, 1)], estado=estado, cuota_inicial=30_000, **_bodega()
        )
        assert duena.post(f"/api/pedidos/{pedido.id}/despachar").status_code == 200


# --- E4 · Productos sin existencias --------------------------------------------------------------


def test_hu08_e4_productos_sin_existencia_no_se_despacha(
    duena: TestClient, db: Session, cliente, labial, polvo
):
    pedido = _pedido(db, cliente, [(labial, 12), (polvo, 1)], **_bodega())

    revision = _verificacion(duena, pedido.id)
    assert [(f["nombre"], f["existencia"], f["faltan"]) for f in revision["faltantes"]] == [
        ("Labial mate", 10, 2),
        ("Polvo compacto", 0, 1),
    ]
    respuesta = duena.post(f"/api/pedidos/{pedido.id}/despachar")

    assert respuesta.status_code == 409
    assert respuesta.json() == {
        "detail": (
            "No hay existencias suficientes: Labial mate (faltan 2), Polvo compacto (falta 1)."
        ),
        "campo": "existencias",
    }
    db.refresh(labial)
    assert labial.existencia == 10


def test_hu08_e4_usa_la_existencia_de_hoy_no_la_de_cuando_se_registro(
    duena: TestClient, db: Session, cliente, labial
):
    pedido = _pedido(db, cliente, [(labial, 3)], **_bodega())
    labial.existencia = 2  # otro despacho se llevó unidades
    db.commit()

    assert duena.post(f"/api/pedidos/{pedido.id}/despachar").status_code == 409

    labial.existencia = 3  # llegaron del proveedor (HU07)
    db.commit()
    assert duena.post(f"/api/pedidos/{pedido.id}/despachar").status_code == 200
    db.refresh(labial)
    assert labial.existencia == 0


# --- E5 · Condiciones sin definir --------------------------------------------------------------


def test_hu08_e5_sin_modalidad_ni_fecha_pide_completarlas(
    duena: TestClient, db: Session, cliente, labial
):
    pedido = _pedido(db, cliente, [(labial, 1)])

    revision = _verificacion(duena, pedido.id)
    assert [c["campo"] for c in revision["condiciones_faltantes"]] == [
        "modalidad_entrega",
        "fecha_entrega_acordada",
    ]
    respuesta = duena.post(f"/api/pedidos/{pedido.id}/despachar")

    assert respuesta.status_code == 409
    assert respuesta.json()["campo"] == "entrega"
    assert respuesta.json()["detail"].startswith("Completa las condiciones de entrega")


def test_hu08_e5_domicilio_sin_direccion_ni_costo(duena: TestClient, db: Session, cliente, labial):
    pedido = _pedido(
        db, cliente, [(labial, 1)], modalidad_entrega="domicilio", fecha_entrega_acordada=MANANA
    )
    campos = [c["campo"] for c in _verificacion(duena, pedido.id)["condiciones_faltantes"]]
    assert campos == ["direccion_entrega", "costo_envio"]
    assert duena.post(f"/api/pedidos/{pedido.id}/despachar").status_code == 409


def test_hu08_e5_guardar_entrega_valida_cada_campo(duena: TestClient, db: Session, cliente, labial):
    pedido = _pedido(db, cliente, [(labial, 1)])

    respuesta = duena.put(
        f"/api/pedidos/{pedido.id}/entrega",
        json={"modalidad_entrega": "domicilio", "costo_envio": -1},
    )

    assert respuesta.status_code == 422
    errores = {e["loc"][-1]: e["msg"] for e in respuesta.json()["detail"]}
    assert errores == {
        "fecha_entrega_acordada": "Escribe la fecha y hora acordadas para la entrega.",
        "direccion_entrega": "Escribe la dirección de entrega.",
        "costo_envio": "El costo del envío debe ser $0 o más.",
    }


def test_hu08_e5_repartidor_con_telefono_invalido_o_sin_nombre(
    duena: TestClient, db: Session, cliente, labial
):
    pedido = _pedido(db, cliente, [(labial, 1)])
    base = {**_bodega(), "fecha_entrega_acordada": MANANA.isoformat()}

    malo = duena.put(
        f"/api/pedidos/{pedido.id}/entrega",
        json={**base, "repartidor_nombre": "Carlos", "repartidor_telefono": "12345"},
    )
    sin_nombre = duena.put(
        f"/api/pedidos/{pedido.id}/entrega", json={**base, "repartidor_telefono": "3105550000"}
    )

    assert malo.status_code == sin_nombre.status_code == 422
    assert malo.json()["detail"][0]["loc"][-1] == "repartidor_telefono"
    assert sin_nombre.json()["detail"][0]["loc"][-1] == "repartidor_nombre"


# --- Entrega (HU08 + HU10) ------------------------------------------------------------------


def test_hu08_entregar_credito_menor_a_100000_genera_la_deuda_con_el_envio(
    duena: TestClient, db: Session, cliente, labial
):
    pedido = _pedido(db, cliente, [(labial, 1)], **_domicilio(8_000))
    duena.post(f"/api/pedidos/{pedido.id}/despachar")
    assert db.scalar(select(Deuda).where(Deuda.pedido_id == pedido.id)) is None

    respuesta = duena.post(f"/api/pedidos/{pedido.id}/entregar")

    assert respuesta.status_code == 200
    assert respuesta.json()["estado"] == "entregado"
    assert respuesta.json()["entregado_en"] is not None
    deuda = db.scalar(select(Deuda).where(Deuda.pedido_id == pedido.id))
    assert (deuda.valor_total, deuda.costo_envio, deuda.saldo) == (25_000, 8_000, 33_000)


def test_hu08_entregar_listo_para_recoger(duena: TestClient, db: Session, cliente, labial):
    pedido = _pedido(
        db, cliente, [(labial, 1)], modalidad_pago="contado", estado_pago="pagado", **_bodega()
    )
    duena.post(f"/api/pedidos/{pedido.id}/despachar")

    assert duena.post(f"/api/pedidos/{pedido.id}/entregar").json()["estado"] == "entregado"
    assert db.scalar(select(Deuda).where(Deuda.pedido_id == pedido.id)) is None  # contado


def test_hu08_entregar_antes_de_despachar_no_se_permite(
    duena: TestClient, db: Session, cliente, labial
):
    pedido = _pedido(db, cliente, [(labial, 1)], **_bodega())

    respuesta = duena.post(f"/api/pedidos/{pedido.id}/entregar")

    assert respuesta.status_code == 409
    assert "se marca como entregado después de despacharlo" in respuesta.json()["detail"]


def test_hu08_no_se_despacha_dos_veces_ni_se_cambia_la_entrega_despues(
    duena: TestClient, db: Session, cliente, labial
):
    pedido = _pedido(db, cliente, [(labial, 1)], **_bodega())
    duena.post(f"/api/pedidos/{pedido.id}/despachar")

    otra_vez = duena.post(f"/api/pedidos/{pedido.id}/despachar")
    cambio = duena.put(
        f"/api/pedidos/{pedido.id}/entrega",
        json={**_bodega(), "fecha_entrega_acordada": MANANA.isoformat()},
    )

    assert otra_vez.status_code == cambio.status_code == 409
    assert "Listo para recoger" in otra_vez.json()["detail"]
    db.refresh(labial)
    assert labial.existencia == 9  # se descontó una sola vez


# --- Permisos y casos límite ----------------------------------------------------------------------


def test_hu08_el_contador_consulta_pero_no_despacha(
    contador: TestClient, db: Session, cliente, labial
):
    pedido = _pedido(db, cliente, [(labial, 1)], **_bodega())

    assert contador.get(f"/api/pedidos/{pedido.id}").status_code == 200
    assert contador.get(f"/api/pedidos/{pedido.id}/despacho").status_code == 200
    assert contador.post(f"/api/pedidos/{pedido.id}/despachar").status_code == 403
    assert contador.post(f"/api/pedidos/{pedido.id}/entregar").status_code == 403
    entrega = {**_bodega(), "fecha_entrega_acordada": MANANA.isoformat()}
    assert contador.put(f"/api/pedidos/{pedido.id}/entrega", json=entrega).status_code == 403


def test_hu08_sin_sesion_y_pedido_inexistente(client: TestClient, duena: TestClient):
    assert duena.get("/api/pedidos/999999").status_code == 404
    assert duena.post("/api/pedidos/999999/despachar").json() == {"detail": "El pedido no existe."}
    client.post("/api/auth/logout")
    assert client.get("/api/pedidos/1/despacho").status_code == 401


# --- Lista de pedidos e Inicio de la Dueña -------------------------------------------------------


def test_hu08_lista_e_inicio_muestran_listos_para_despachar_en_camino_y_por_recoger(
    duena: TestClient, db: Session, cliente, labial, polvo
):
    listo = _pedido(db, cliente, [(labial, 1)], **_domicilio())
    sin_existencia = _pedido(db, cliente, [(polvo, 1)], **_bodega())
    _pedido(db, cliente, [(labial, 1)])  # sin condiciones de entrega
    en_camino = _pedido(db, cliente, [(labial, 1)], **_domicilio())
    duena.put(
        f"/api/pedidos/{en_camino.id}/entrega",
        json={
            **_domicilio(),
            "fecha_entrega_acordada": MANANA.isoformat(),
            "repartidor_nombre": "Carlos Mesa",
        },
    )
    duena.post(f"/api/pedidos/{en_camino.id}/despachar")
    por_recoger = _pedido(db, cliente, [(labial, 1)], **_bodega())
    duena.post(f"/api/pedidos/{por_recoger.id}/despachar")

    lista = {p["id"]: p["listo_para_despachar"] for p in duena.get("/api/pedidos").json()}
    inicio = duena.get("/api/inicio").json()

    assert lista[listo.id] is True and lista[sin_existencia.id] is False
    assert inicio["listos_para_despachar"] == 1
    assert [(p["id"], p["repartidor_nombre"]) for p in inicio["en_camino"]] == [
        (en_camino.id, "Carlos Mesa")
    ]
    assert [p["id"] for p in inicio["listos_para_recoger"]] == [por_recoger.id]
