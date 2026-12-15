"""HU15 · Actualizar estado de cuenta (RN07): E1 a E3.

El estado de cuenta no se guarda: se arma en cada consulta con las deudas (HU10), la cuota
inicial (HU04) y los abonos (HU14). Las deudas nacen con `al_cambiar_estado`, como en la app.
"""

from datetime import UTC, datetime, timedelta

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from backend.modelos import Abono, Cliente, DetallePedido, Deuda, Pedido, Producto
from backend.servicios.cartera import al_cambiar_estado, estado_de_cuenta
from backend.servicios.estado_cuenta_pdf import generar_pdf

# En conftest: "Labial mate" vale $25.000 y "Polvo compacto" $38.000.
HOY = datetime.now(UTC)


def _deuda(
    db: Session,
    cliente: Cliente,
    lineas: list[tuple[Producto, int]],
    creado_en: datetime,
    cuota_inicial: int | None = None,
) -> Deuda:
    """Crédito < $100.000 que se entrega, o ≥ $100.000 cuya cuota se paga: nace su deuda."""
    total = sum(p.valor_venta * c for p, c in lineas)
    pedido = Pedido(
        cliente_id=cliente.id,
        modalidad_pago="credito",
        estado="esperando_cuota_inicial" if cuota_inicial else "despachado",
        total=total,
        cuota_inicial=cuota_inicial,
        creado_en=creado_en,
        detalle=[
            DetallePedido(producto_id=p.id, cantidad=c, valor_unitario=p.valor_venta)
            for p, c in lineas
        ],
    )
    db.add(pedido)
    db.commit()
    estado = "cuota_inicial_abonada" if cuota_inicial else "entregado"
    deuda = al_cambiar_estado(db, pedido, estado)
    db.commit()
    assert deuda is not None
    return deuda


def _abono(db: Session, deuda: Deuda, valor: int, fecha: datetime, medio="efectivo") -> None:
    """Un abono con fecha conocida (HU14 baja el saldo de su deuda en la misma transacción)."""
    db.add(Abono(deuda_id=deuda.id, valor=valor, medio=medio, registrado_en=fecha))
    deuda.saldo -= valor
    db.commit()


def _movimientos(contador: TestClient, cliente: Cliente) -> tuple[dict, list[tuple]]:
    cuerpo = contador.get(f"/api/clientes/{cliente.id}/estado-de-cuenta").json()
    filas = [
        (m["tipo"], m["pedido_id"], m["cargo"], m["abono"], m["saldo"])
        for m in cuerpo["movimientos"]
    ]
    return cuerpo, filas


# --- E1 · Actualización por abono ---------------------------------------------------------


def test_hu15_e1_abono_aparece_con_el_nuevo_saldo(
    contador: TestClient, db: Session, cliente, productos
):
    labial, polvo = productos
    deuda = _deuda(db, cliente, [(labial, 1), (polvo, 1)], HOY - timedelta(days=3))  # $63.000

    # El abono entra por el endpoint de HU14: el estado de cuenta no se toca a mano.
    respuesta = contador.post(
        f"/api/deudas/{deuda.id}/abonos", json={"valor": 20_000, "medio": "efectivo"}
    )
    assert respuesta.status_code == 201

    cuerpo, filas = _movimientos(contador, cliente)
    assert filas == [
        ("compra", deuda.pedido_id, 63_000, 0, 63_000),
        ("abono", deuda.pedido_id, 0, 20_000, 43_000),
    ]
    assert cuerpo["movimientos"][-1]["medio"] == "efectivo"
    assert cuerpo["saldo_total"] == 43_000


# --- E2 · Actualización por nueva deuda ---------------------------------------------------


def test_hu15_e2_nueva_deuda_se_incluye_y_suma_al_saldo_total(
    contador: TestClient, db: Session, cliente, productos
):
    labial, polvo = productos
    primera = _deuda(db, cliente, [(labial, 1)], HOY - timedelta(days=5))  # $25.000
    antes, _ = _movimientos(contador, cliente)
    assert antes["saldo_total"] == 25_000

    segunda = _deuda(db, cliente, [(polvo, 1)], HOY - timedelta(days=1))  # $38.000

    despues, filas = _movimientos(contador, cliente)
    assert filas == [
        ("compra", primera.pedido_id, 25_000, 0, 25_000),
        ("compra", segunda.pedido_id, 38_000, 0, 63_000),
    ]
    assert despues["saldo_total"] == 63_000
    assert [c["pedido_id"] for c in despues["compras"]] == [primera.pedido_id, segunda.pedido_id]


def test_hu15_e2_compra_con_cuota_inicial_muestra_la_cuota_como_movimiento(
    contador: TestClient, db: Session, cliente, productos
):
    labial, _ = productos
    deuda = _deuda(db, cliente, [(labial, 6)], HOY - timedelta(days=2), cuota_inicial=40_000)

    cuerpo, filas = _movimientos(contador, cliente)

    assert filas == [
        ("compra", deuda.pedido_id, 150_000, 0, 150_000),
        ("cuota_inicial", deuda.pedido_id, 0, 40_000, 110_000),
    ]
    assert cuerpo["saldo_total"] == 110_000


# --- E3 · Orden de los movimientos --------------------------------------------------------


def test_hu15_e3_compras_y_abonos_se_ordenan_por_fecha(
    contador: TestClient, db: Session, cliente, productos
):
    labial, polvo = productos
    vieja = _deuda(db, cliente, [(polvo, 2)], HOY - timedelta(days=20))  # $76.000
    _abono(db, vieja, 10_000, HOY - timedelta(days=15))
    nueva = _deuda(db, cliente, [(labial, 2)], HOY - timedelta(days=10))  # $50.000
    _abono(db, vieja, 6_000, HOY - timedelta(days=8))
    _abono(db, nueva, 5_000, HOY - timedelta(days=2), medio="transferencia_nequi")

    cuerpo, filas = _movimientos(contador, cliente)

    assert filas == [
        ("compra", vieja.pedido_id, 76_000, 0, 76_000),
        ("abono", vieja.pedido_id, 0, 10_000, 66_000),
        ("compra", nueva.pedido_id, 50_000, 0, 116_000),
        ("abono", vieja.pedido_id, 0, 6_000, 110_000),
        ("abono", nueva.pedido_id, 0, 5_000, 105_000),
    ]
    fechas = [m["fecha"] for m in cuerpo["movimientos"]]
    assert fechas == sorted(fechas, key=datetime.fromisoformat)
    # El saldo después del último movimiento es el saldo pendiente.
    assert cuerpo["movimientos"][-1]["saldo"] == cuerpo["saldo_total"] == 105_000


def test_hu15_e3_cliente_sin_deudas_no_tiene_movimientos(contador: TestClient, cliente):
    cuerpo, filas = _movimientos(contador, cliente)

    assert filas == []
    assert cuerpo["situacion"] == "sin_movimientos"


def test_hu15_e3_pdf_lista_los_movimientos(db: Session, cliente, productos):
    labial, _ = productos
    deuda = _deuda(db, cliente, [(labial, 2)], HOY - timedelta(days=4))
    _abono(db, deuda, 15_000, HOY - timedelta(days=1), medio="transferencia_bancolombia")

    texto = generar_pdf(estado_de_cuenta(db, cliente.id), comprimir=False).decode("latin-1")

    assert "Movimientos" in texto
    assert f"Compra · pedido #{deuda.pedido_id}" in texto
    assert "Abono · Transferencia Bancolombia" in texto
    assert "$ 35.000" in texto
