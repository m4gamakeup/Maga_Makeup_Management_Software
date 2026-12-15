"""HU06 · Registrar proveedor (nombre, teléfono y productos que ofrece).

E1 registro exitoso y aparece en el listado · E2 proveedor duplicado (mismo teléfono) ·
E3 datos incompletos (falta nombre o teléfono). Además, editar el proveedor (decisión de boriss,
14 dic 2026).

Fixture `productos`: Labial mate (Distribuidora Ejemplo a $12.000, teléfono 3110000000) y
Polvo compacto (sin proveedor a $20.000).
"""

from fastapi.testclient import TestClient
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from backend.modelos import Producto, ProductoProveedor, Proveedor

NUEVO = {"nombre": "Cosméticos del Valle", "telefono": "+57 312 444 5566", "productos": []}


def _campos(respuesta) -> dict[str, str]:
    return {error["loc"][-1]: error["msg"] for error in respuesta.json()["detail"]}


def _cuantos(db: Session) -> int:
    return db.scalar(select(func.count()).select_from(Proveedor))


def test_hu06_e1_registro_exitoso_aparece_en_listado(duena: TestClient):
    respuesta = duena.post("/api/proveedores", json=NUEVO)

    assert respuesta.status_code == 201
    creado = respuesta.json()
    assert creado["nombre"] == "Cosméticos del Valle"
    assert creado["telefono"] == "3124445566"
    assert creado["productos"] == []
    lista = duena.get("/api/proveedores/lista").json()
    assert {
        "id": creado["id"],
        "nombre": "Cosméticos del Valle",
        "telefono": "3124445566",
        "productos": 0,
    } in lista
    # También queda disponible en los selectores de Inventario.
    assert any(p["id"] == creado["id"] for p in duena.get("/api/proveedores").json())


def test_hu06_e1_guarda_productos_que_ofrece(
    duena: TestClient, db: Session, productos: list[Producto]
):
    labial, polvo = productos
    datos = {
        **NUEVO,
        "productos": [
            {"producto_id": labial.id, "precio_compra": 15_000},
            {"producto_id": polvo.id, "precio_compra": 18_000},
        ],
    }

    respuesta = duena.post("/api/proveedores", json=datos)

    assert respuesta.status_code == 201
    ofrecidos = {p["nombre"]: p["precio_compra"] for p in respuesta.json()["productos"]}
    assert ofrecidos == {"Labial mate": 15_000, "Polvo compacto": 18_000}
    db.refresh(labial)
    db.refresh(polvo)
    # El precio de referencia es el más alto de sus proveedores.
    assert labial.precio_compra == 15_000
    assert polvo.precio_compra == 20_000
    fila = next(
        f for f in duena.get("/api/proveedores/lista").json() if f["id"] == respuesta.json()["id"]
    )
    assert fila["productos"] == 2


def test_hu06_e1_fijo_de_medellin_es_valido(duena: TestClient):
    respuesta = duena.post("/api/proveedores", json={**NUEVO, "telefono": "604 444 5566"})

    assert respuesta.status_code == 201
    assert respuesta.json()["telefono"] == "6044445566"


def test_hu06_e2_telefono_duplicado_no_se_guarda(
    duena: TestClient, db: Session, productos: list[Producto]
):
    existente = db.scalar(select(Proveedor))
    antes = _cuantos(db)

    # Mismo número escrito de otra forma.
    respuesta = duena.post(
        "/api/proveedores", json={**NUEVO, "nombre": "Otro nombre", "telefono": "+57 311 000 0000"}
    )

    assert respuesta.status_code == 409
    cuerpo = respuesta.json()
    assert (
        cuerpo["detail"] == "Ya hay un proveedor registrado con ese teléfono: Distribuidora Ejemplo"
    )
    assert cuerpo["campo"] == "telefono"
    assert cuerpo["existente_id"] == existente.id
    assert _cuantos(db) == antes


def test_hu06_e3_falta_nombre(duena: TestClient, db: Session):
    respuesta = duena.post("/api/proveedores", json={**NUEVO, "nombre": "  "})

    assert respuesta.status_code == 422
    assert _campos(respuesta) == {"nombre": "Escribe el nombre del proveedor."}
    assert _cuantos(db) == 0


def test_hu06_e3_falta_telefono(duena: TestClient, db: Session):
    respuesta = duena.post("/api/proveedores", json={"nombre": "Cosméticos del Valle"})

    assert respuesta.status_code == 422
    assert _campos(respuesta) == {"telefono": "Escribe el teléfono del proveedor."}
    assert _cuantos(db) == 0


def test_hu06_e3_faltan_ambos_senala_los_dos_campos(duena: TestClient, db: Session):
    respuesta = duena.post("/api/proveedores", json={"nombre": "", "telefono": ""})

    assert respuesta.status_code == 422
    assert _campos(respuesta) == {
        "nombre": "Escribe el nombre del proveedor.",
        "telefono": "Escribe el teléfono del proveedor.",
    }
    assert _cuantos(db) == 0


def test_hu06_e3_telefono_invalido_no_se_guarda(duena: TestClient, db: Session):
    respuesta = duena.post("/api/proveedores", json={**NUEVO, "telefono": "4445566"})

    assert respuesta.status_code == 422
    assert "telefono" in _campos(respuesta)
    assert _cuantos(db) == 0


def test_hu06_producto_sin_precio_no_se_guarda(
    duena: TestClient, db: Session, productos: list[Producto]
):
    datos = {**NUEVO, "productos": [{"producto_id": productos[0].id, "precio_compra": ""}]}

    respuesta = duena.post("/api/proveedores", json=datos)

    assert respuesta.status_code == 422
    assert _campos(respuesta) == {"precio_compra": "Escribe a qué precio se compró."}
    assert _cuantos(db) == 1  # solo el del fixture


def test_hu06_producto_repetido_o_inexistente_no_se_guarda(
    duena: TestClient, db: Session, productos: list[Producto]
):
    labial = productos[0]
    repetido = {
        **NUEVO,
        "productos": [
            {"producto_id": labial.id, "precio_compra": 1_000},
            {"producto_id": labial.id, "precio_compra": 2_000},
        ],
    }
    inexistente = {**NUEVO, "productos": [{"producto_id": 9999, "precio_compra": 1_000}]}

    assert duena.post("/api/proveedores", json=repetido).status_code == 422
    assert duena.post("/api/proveedores", json=inexistente).status_code == 422
    assert _cuantos(db) == 1


def test_hu06_contador_tambien_puede_registrar(contador: TestClient):
    assert contador.post("/api/proveedores", json=NUEVO).status_code == 201


def test_hu06_sin_sesion_no_puede_registrar(client: TestClient):
    assert client.post("/api/proveedores", json=NUEVO).status_code == 401


def test_hu06_detalle_y_404(duena: TestClient, productos: list[Producto]):
    proveedor_id = duena.get("/api/proveedores/lista").json()[0]["id"]

    detalle = duena.get(f"/api/proveedores/{proveedor_id}").json()

    assert detalle["productos"][0]["nombre"] == "Labial mate"
    assert detalle["productos"][0]["precio_compra"] == 12_000
    assert duena.get("/api/proveedores/9999").status_code == 404


def test_hu06_editar_datos_y_productos(duena: TestClient, db: Session, productos: list[Producto]):
    labial, polvo = productos
    creado = duena.post(
        "/api/proveedores",
        json={**NUEVO, "productos": [{"producto_id": labial.id, "precio_compra": 15_000}]},
    ).json()

    respuesta = duena.put(
        f"/api/proveedores/{creado['id']}",
        json={
            "nombre": "Cosméticos del Valle SAS",
            "telefono": "3124445566",
            "productos": [{"producto_id": polvo.id, "precio_compra": 25_000}],
        },
    )

    assert respuesta.status_code == 200
    editado = respuesta.json()
    assert editado["nombre"] == "Cosméticos del Valle SAS"
    assert [p["nombre"] for p in editado["productos"]] == ["Polvo compacto"]
    db.refresh(labial)
    db.refresh(polvo)
    assert labial.precio_compra == 12_000  # vuelve al único proveedor que le queda
    assert polvo.precio_compra == 25_000


def test_hu06_editar_no_quita_el_unico_precio_de_un_producto(
    duena: TestClient, db: Session, productos: list[Producto]
):
    proveedor = db.scalar(select(Proveedor))

    respuesta = duena.put(
        f"/api/proveedores/{proveedor.id}",
        json={"nombre": proveedor.nombre, "telefono": proveedor.telefono, "productos": []},
    )

    assert respuesta.status_code == 422
    assert "Labial mate" in _campos(respuesta)["productos"]
    assert db.scalar(select(func.count()).select_from(ProductoProveedor)) == 2


def test_hu06_editar_con_telefono_de_otro_proveedor_es_conflicto(
    duena: TestClient, productos: list[Producto]
):
    creado = duena.post("/api/proveedores", json=NUEVO).json()

    respuesta = duena.put(
        f"/api/proveedores/{creado['id']}", json={**NUEVO, "telefono": "3110000000"}
    )

    assert respuesta.status_code == 409
    assert duena.put("/api/proveedores/9999", json=NUEVO).status_code == 404
