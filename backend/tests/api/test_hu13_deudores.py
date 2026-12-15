"""HU13 · Agregar deudor automáticamente: E1 a E3, más los casos que dejan al cliente fuera.

La lista de deudores no se guarda: se arma con las deudas abiertas en cada consulta. Mientras
HU04 y HU08 no existan, la deuda nace llamando a `al_cambiar_estado`, como en las pruebas de HU10.
"""

from datetime import UTC, datetime

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from backend.modelos import Cliente, DetallePedido, Deuda, Pedido, Producto
from backend.servicios.cartera import al_cambiar_estado

# En conftest: "Labial mate" vale $25.000 y "Polvo compacto" $38.000; la clienta es
# Laura Gómez, 3005550112, CC Monterrey, piso 2, local 214.


def _entregar(db: Session, cliente: Cliente, producto: Producto, cantidad: int) -> Deuda:
    """Pedido a crédito menor a $100.000 que pasa a Entregado: ahí nace su deuda (HU10, E1)."""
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


def _otra_clienta(db: Session) -> Cliente:
    otra = Cliente(
        nombre="Ana Ruiz",
        telefono="3015550199",
        direccion_trabajo="CC Gran Plaza",
        direccion_residencia="Carrera 50 # 10-12, Medellín",
    )
    db.add(otra)
    db.commit()
    return otra


# --- E1 · Inclusión automática -----------------------------------------------------------


def test_hu13_e1_deuda_nueva_agrega_al_cliente_con_telefono_y_saldo(
    contador: TestClient, db: Session, cliente, productos
):
    assert contador.get("/api/deudores").json() == []

    _entregar(db, cliente, productos[0], 2)  # 2 × 25.000

    respuesta = contador.get("/api/deudores")
    assert respuesta.status_code == 200
    [deudor] = respuesta.json()
    assert deudor["cliente"] == {
        "id": cliente.id,
        "nombre": "Laura Gómez",
        "telefono": "3005550112",
    }
    assert deudor["saldo"] == 50_000
    assert deudor["deudas"] == 1


def test_hu13_e1_deuda_en_cero_o_cerrada_no_agrega_al_cliente(
    contador: TestClient, db: Session, cliente, productos
):
    deuda = _entregar(db, cliente, productos[0], 1)
    deuda.saldo = 0
    db.commit()
    assert contador.get("/api/deudores").json() == []

    deuda.saldo = 25_000
    deuda.estado = "cerrada"
    deuda.cerrada_en = datetime.now(UTC)
    db.commit()
    assert contador.get("/api/deudores").json() == []


# --- E2 · Cliente ya en la lista ---------------------------------------------------------


def test_hu13_e2_deuda_nueva_no_duplica_al_cliente_y_suma_su_saldo(
    contador: TestClient, db: Session, cliente, productos
):
    labial, polvo = productos
    _entregar(db, cliente, labial, 2)  # 50.000
    assert [d["saldo"] for d in contador.get("/api/deudores").json()] == [50_000]

    _entregar(db, cliente, polvo, 1)  # 38.000

    deudores = contador.get("/api/deudores").json()
    assert len(deudores) == 1
    assert deudores[0]["cliente"]["id"] == cliente.id
    assert deudores[0]["saldo"] == 88_000
    assert deudores[0]["deudas"] == 2


# --- E3 · Consulta de la lista -----------------------------------------------------------


def test_hu13_e3_lista_muestra_nombre_telefono_local_y_saldo_mayor_primero(
    contador: TestClient, db: Session, cliente, productos
):
    labial, polvo = productos
    otra = _otra_clienta(db)
    _entregar(db, cliente, labial, 1)  # Laura: 25.000
    _entregar(db, otra, polvo, 2)  # Ana: 76.000

    deudores = contador.get("/api/deudores").json()

    assert [
        (
            d["cliente"]["nombre"],
            d["cliente"]["telefono"],
            d["direccion_trabajo"],
            d["numero_local"],
            d["saldo"],
        )
        for d in deudores
    ] == [
        ("Ana Ruiz", "3015550199", "CC Gran Plaza", None, 76_000),
        ("Laura Gómez", "3005550112", "CC Monterrey, piso 2", "214", 25_000),
    ]


def test_hu13_e3_la_duena_tambien_consulta_la_lista(
    duena: TestClient, db: Session, cliente, productos
):
    _entregar(db, cliente, productos[0], 1)

    respuesta = duena.get("/api/deudores")

    assert respuesta.status_code == 200
    assert [d["saldo"] for d in respuesta.json()] == [25_000]


def test_hu13_e3_lista_exige_sesion(client: TestClient):
    assert client.get("/api/deudores").status_code == 401


def test_hu13_inicio_cuenta_los_mismos_clientes_de_la_lista(
    contador: TestClient, db: Session, cliente, productos
):
    labial, polvo = productos
    otra = _otra_clienta(db)
    _entregar(db, cliente, labial, 1)
    _entregar(db, cliente, polvo, 1)
    _entregar(db, otra, labial, 3)

    inicio = contador.get("/api/inicio").json()
    deudores = contador.get("/api/deudores").json()

    assert inicio["clientes_con_saldo"] == len(deudores) == 2
    assert [(c["cliente"]["id"], c["saldo"]) for c in inicio["mayor_saldo"]] == [
        (d["cliente"]["id"], d["saldo"]) for d in deudores
    ]
