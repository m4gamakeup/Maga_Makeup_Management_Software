"""HU05 · Autorizar compra: E1 a E3, proveedor más barato, sin proveedor e Inicio.

E1 se prueba por la API (al guardar el pedido). E2 llama a `al_cambiar_estado`, el punto único
que usará HU04 al registrar la cuota inicial completa (igual que las pruebas de HU10).
"""

from fastapi.testclient import TestClient
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from backend.modelos import (
    Cliente,
    Compra,
    DetallePedido,
    Deuda,
    Pedido,
    Producto,
    ProductoProveedor,
    Proveedor,
)
from backend.reglas.autorizacion import AVISO_ESPERANDO_CUOTA
from backend.servicios.cartera import al_cambiar_estado

# En conftest: "Labial mate" ($25.000, 10 en bodega, un proveedor) y "Polvo compacto"
# ($38.000, 0 en bodega, sin proveedor).


def _proveedor(db: Session, nombre: str, telefono: str) -> Proveedor:
    proveedor = Proveedor(nombre=nombre, telefono=telefono)
    db.add(proveedor)
    db.flush()
    return proveedor


def _rubor(db: Session, existencia: int = 0) -> tuple[Producto, Proveedor, Proveedor]:
    """Rubor de $30.000 con dos proveedores: Caro a $9.000 y Barato a $7.000."""
    caro = _proveedor(db, "Proveedor Caro", "3110000001")
    barato = _proveedor(db, "Proveedor Barato", "3110000002")
    rubor = Producto(
        nombre="Rubor",
        marca="Marca C",
        precio_compra=8_000,
        valor_venta=30_000,
        existencia=existencia,
        imagen_ruta="rubor.png",
        proveedores=[
            ProductoProveedor(proveedor_id=caro.id, precio_compra=9_000),
            ProductoProveedor(proveedor_id=barato.id, precio_compra=7_000),
        ],
    )
    db.add(rubor)
    db.commit()
    return rubor, caro, barato


def _crear(cliente: TestClient, cliente_id: int, lineas, modalidad: str = "contado") -> dict:
    respuesta = cliente.post(
        "/api/pedidos",
        json={
            "cliente_id": cliente_id,
            "modalidad_pago": modalidad,
            "lineas": [{"producto_id": p.id, "cantidad": c} for p, c in lineas],
        },
    )
    assert respuesta.status_code == 201, respuesta.text
    return respuesta.json()


def _compras(db: Session, pedido_id: int) -> list[Compra]:
    db.expire_all()
    return list(db.scalars(select(Compra).where(Compra.pedido_id == pedido_id).order_by(Compra.id)))


# --- E1 · Autorización automática sin cuota inicial ------------------------------------


def test_hu05_e1_contado_que_requiere_compra_queda_autorizado(
    duena: TestClient, db: Session, cliente: Cliente, productos
):
    rubor, _, barato = _rubor(db, existencia=1)

    pedido = _crear(duena, cliente.id, [(rubor, 3)])

    assert pedido["estado"] == "autorizado"
    assert pedido["requiere_compra"] is True
    assert pedido["aviso_compra"] is None
    compras = _compras(db, pedido["id"])
    assert len(compras) == 1
    compra = compras[0]
    assert (compra.estado, compra.proveedor_id) == ("por_recibir", barato.id)
    # Se compran solo las unidades que faltaban (3 pedidas, 1 en bodega).
    assert [(c.producto_id, c.cantidad_comprada, c.precio_compra) for c in compra.lineas] == [
        (rubor.id, 2, 7_000)
    ]


def test_hu05_e1_credito_menor_a_100000_que_requiere_compra_queda_autorizado(
    duena: TestClient, db: Session, cliente: Cliente, productos
):
    rubor, _, _ = _rubor(db)

    pedido = _crear(duena, cliente.id, [(rubor, 1)], modalidad="credito")

    assert pedido["estado"] == "autorizado"
    assert len(_compras(db, pedido["id"])) == 1
    assert db.scalar(select(func.count()).select_from(Deuda)) == 0  # la deuda nace al entregar


def test_hu05_e1_pedido_sin_faltantes_queda_registrado_sin_compras(
    duena: TestClient, db: Session, cliente: Cliente, productos
):
    pedido = _crear(duena, cliente.id, [(productos[0], 2)])

    assert pedido["estado"] == "registrado"
    assert pedido["aviso_compra"] is None
    assert _compras(db, pedido["id"]) == []


def test_hu05_e1_una_compra_por_proveedor_al_mas_barato_de_cada_producto(
    duena: TestClient, db: Session, cliente: Cliente, productos
):
    rubor, caro, barato = _rubor(db)
    # La sombra es más barata con el proveedor "Caro": sale en otra compra.
    sombra = Producto(
        nombre="Sombra",
        marca="Marca D",
        precio_compra=5_000,
        valor_venta=20_000,
        existencia=0,
        imagen_ruta="sombra.png",
        proveedores=[
            ProductoProveedor(proveedor_id=caro.id, precio_compra=5_000),
            ProductoProveedor(proveedor_id=barato.id, precio_compra=6_000),
        ],
    )
    db.add(sombra)
    db.commit()

    pedido = _crear(duena, cliente.id, [(rubor, 2), (sombra, 1), (productos[0], 1)])

    compras = _compras(db, pedido["id"])
    por_proveedor = {
        c.proveedor_id: [(d.producto_id, d.cantidad_comprada, d.precio_compra) for d in c.lineas]
        for c in compras
    }
    assert por_proveedor == {
        barato.id: [(rubor.id, 2, 7_000)],
        caro.id: [(sombra.id, 1, 5_000)],
    }
    # El labial tenía existencias: no entra en ninguna compra.


def test_hu05_e1_las_compras_aparecen_en_compras_por_recibir(
    duena: TestClient, db: Session, cliente: Cliente, productos
):
    rubor, _, barato = _rubor(db)
    pedido = _crear(duena, cliente.id, [(rubor, 2)])

    lista = duena.get("/api/compras").json()

    assert [(c["pedido_id"], c["estado"], c["proveedor"]["id"], c["total"]) for c in lista] == [
        (pedido["id"], "por_recibir", barato.id, 14_000)
    ]
    assert lista[0]["registrada_por"] is not None


# --- Productos sin proveedor ------------------------------------------------------------


def test_hu05_producto_sin_proveedor_autoriza_y_avisa(
    duena: TestClient, db: Session, cliente: Cliente, productos
):
    rubor, _, _ = _rubor(db)
    polvo = productos[1]  # sin existencias y sin proveedor

    pedido = _crear(duena, cliente.id, [(rubor, 1), (polvo, 1)])

    assert pedido["estado"] == "autorizado"
    assert pedido["aviso_compra"] == (
        "Compra autorizada, pero Polvo compacto no tiene proveedor: regístrala a mano en Compras."
    )
    compras = _compras(db, pedido["id"])
    assert [d.producto_id for c in compras for d in c.lineas] == [rubor.id]

    en_lista = duena.get("/api/pedidos").json()[0]
    assert en_lista["compra_sin_proveedor"] is True
    assert en_lista["aviso_compra"] == pedido["aviso_compra"]
    assert duena.get("/api/inicio").json()["autorizados_sin_proveedor"] == 1


def test_hu05_todos_sin_proveedor_autoriza_sin_crear_compras(
    duena: TestClient, db: Session, cliente: Cliente, productos
):
    pedido = _crear(duena, cliente.id, [(productos[1], 1)])

    assert pedido["estado"] == "autorizado"
    assert _compras(db, pedido["id"]) == []
    assert pedido["aviso_compra"].startswith("Compra autorizada, pero Polvo compacto")


# --- E2 · Autorización tras abonar la cuota inicial -------------------------------------


def _credito_esperando_cuota(db: Session, cliente: Cliente, rubor: Producto) -> Pedido:
    """Crédito de 4 rubores ($120.000) sin existencias, con cuota de $20.000 por pagar."""
    pedido = Pedido(
        cliente_id=cliente.id,
        modalidad_pago="credito",
        estado="esperando_cuota_inicial",
        total=120_000,
        cuota_inicial=20_000,
        requiere_compra=True,
        detalle=[
            DetallePedido(
                producto_id=rubor.id,
                cantidad=4,
                valor_unitario=30_000,
                existencia_al_registrar=0,
                faltantes=4,
            )
        ],
    )
    db.add(pedido)
    db.commit()
    db.refresh(pedido)
    return pedido


def test_hu05_e2_credito_desde_100000_se_autoriza_al_abonar_la_cuota(
    db: Session, almacen, cliente: Cliente, productos
):
    rubor, _, barato = _rubor(db)
    pedido = _credito_esperando_cuota(db, cliente, rubor)

    deuda = al_cambiar_estado(db, pedido, "cuota_inicial_abonada")
    db.commit()

    assert pedido.estado == "autorizado"
    # La deuda de HU10 se crea antes de autorizar, en la misma transacción.
    assert deuda is not None and deuda.saldo == 100_000
    compras = _compras(db, pedido.id)
    assert [(c.proveedor_id, c.estado) for c in compras] == [(barato.id, "por_recibir")]
    assert [(d.cantidad_comprada, d.precio_compra) for d in compras[0].lineas] == [(4, 7_000)]


def test_hu05_e2_sin_faltantes_queda_en_cuota_inicial_abonada(
    db: Session, almacen, cliente: Cliente, productos
):
    rubor, _, _ = _rubor(db)
    pedido = _credito_esperando_cuota(db, cliente, rubor)
    pedido.requiere_compra = False
    db.commit()

    al_cambiar_estado(db, pedido, "cuota_inicial_abonada")
    db.commit()

    assert pedido.estado == "cuota_inicial_abonada"
    assert _compras(db, pedido.id) == []


def test_hu05_e2_autorizar_no_se_repite_al_entregar(
    db: Session, almacen, cliente: Cliente, productos
):
    rubor, _, _ = _rubor(db)
    pedido = _credito_esperando_cuota(db, cliente, rubor)
    al_cambiar_estado(db, pedido, "cuota_inicial_abonada")
    db.commit()

    al_cambiar_estado(db, pedido, "entregado")
    db.commit()

    assert pedido.estado == "entregado"
    assert len(_compras(db, pedido.id)) == 1


# --- E3 · No autorizar sin cuota inicial ------------------------------------------------


def test_hu05_e3_credito_desde_100000_no_se_autoriza_sin_cuota(
    duena: TestClient, db: Session, cliente: Cliente, productos
):
    rubor, _, _ = _rubor(db)

    pedido = _crear(duena, cliente.id, [(rubor, 4)], modalidad="credito")  # $120.000

    assert pedido["estado"] == "cuota_inicial_por_fijar"
    assert pedido["aviso_compra"] == AVISO_ESPERANDO_CUOTA
    assert _compras(db, pedido["id"]) == []
    en_lista = duena.get("/api/pedidos").json()[0]
    assert en_lista["aviso_compra"] == "La compra se autorizará cuando se abone la cuota inicial."
    assert en_lista["compra_sin_proveedor"] is False


def test_hu05_e3_esperando_cuota_muestra_el_aviso(
    duena: TestClient, db: Session, cliente: Cliente, productos
):
    rubor, _, _ = _rubor(db)
    pedido = _credito_esperando_cuota(db, cliente, rubor)

    en_lista = {p["id"]: p for p in duena.get("/api/pedidos").json()}[pedido.id]

    assert en_lista["estado"] == "esperando_cuota_inicial"
    assert en_lista["aviso_compra"] == AVISO_ESPERANDO_CUOTA


def test_hu05_e3_sin_faltantes_no_muestra_aviso(
    duena: TestClient, db: Session, cliente: Cliente, productos
):
    # 4 labiales ($100.000) con 10 en bodega: espera la cuota pero no hay nada que comprar.
    pedido = _crear(duena, cliente.id, [(productos[0], 4)], modalidad="credito")

    assert pedido["estado"] == "cuota_inicial_por_fijar"
    assert pedido["aviso_compra"] is None


# --- Inicio -----------------------------------------------------------------------------


def test_hu05_inicio_necesita_compra_cuenta_solo_lo_no_autorizado(
    duena: TestClient, db: Session, cliente: Cliente, productos
):
    rubor, _, _ = _rubor(db)
    _crear(duena, cliente.id, [(rubor, 1)])  # autorizado al guardarlo
    _crear(duena, cliente.id, [(rubor, 4)], modalidad="credito")  # espera la cuota

    inicio = duena.get("/api/inicio").json()

    assert inicio["requieren_compra"] == 1
    assert inicio["compras_por_recibir"] == 1
    assert inicio["autorizados_sin_proveedor"] == 0
