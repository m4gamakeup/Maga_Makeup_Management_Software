"""HU07 · Registrar llegada de productos. Escenarios de Notion y decisiones del Product Owner
(Alejandro, 12 dic 2026): la compra se registra primero (por recibir) y luego su llegada; por
producto se anotan las unidades que llegaron y las que pasan la revisión de calidad; la compra se
cierra en esa llegada aunque falten unidades.

E1 llegada completa · E2 producto nuevo · E3 llegada con faltantes · E4 producto rechazado en
calidad · E5 datos inválidos.

Fixture `productos`: Labial mate (existencia 10, Distribuidora Ejemplo a $12.000) y
Polvo compacto (existencia 0, sin proveedor a $20.000).
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from backend.modelos import Producto
from backend.tests.api.conftest import PNG_BASE64


def _campos(respuesta) -> dict[str, str]:
    """Errores 422 por ruta sin "body", p. ej. {"lineas.0.cantidad_recibida": "..."}."""
    return {
        ".".join(str(p) for p in error["loc"] if p != "body"): error["msg"]
        for error in respuesta.json()["detail"]
    }


def _proveedor_id(productos: list[Producto]) -> int:
    return productos[0].proveedores[0].proveedor_id


def _compra(cliente: TestClient, proveedor_id: int, *lineas: tuple[int, int, int]) -> dict:
    """Registra una compra por recibir: cada línea es (producto_id, cantidad, precio)."""
    respuesta = cliente.post(
        "/api/compras",
        json={
            "proveedor_id": proveedor_id,
            "lineas": [
                {"producto_id": p, "cantidad_comprada": c, "precio_compra": precio}
                for p, c, precio in lineas
            ],
        },
    )
    assert respuesta.status_code == 201, respuesta.json()
    return respuesta.json()


def _llegada(
    cliente: TestClient, compra_id: int, *lineas: tuple[int, int, int, str | None]
) -> object:
    """Registra la llegada: cada línea es (producto_id, recibidas, aprobadas, observaciones)."""
    return cliente.post(
        f"/api/compras/{compra_id}/llegada",
        json={
            "lineas": [
                {
                    "producto_id": p,
                    "cantidad_recibida": recibidas,
                    "cantidad_aprobada": aprobadas,
                    "observaciones": observaciones,
                }
                for p, recibidas, aprobadas, observaciones in lineas
            ]
        },
    )


def _existencia(cliente: TestClient, producto_id: int) -> int:
    return cliente.get(f"/api/productos/{producto_id}").json()["existencia"]


# Registrar la compra (paso previo a la llegada)


def test_hu07_registrar_compra_queda_por_recibir_sin_cambiar_existencias(
    duena: TestClient, productos
) -> None:
    labial, polvo = productos

    compra = _compra(duena, _proveedor_id(productos), (labial.id, 5, 12_000), (polvo.id, 2, 20_000))

    assert compra["estado"] == "por_recibir"
    assert compra["proveedor"]["nombre"] == "Distribuidora Ejemplo"
    assert compra["total"] == 100_000
    assert compra["unidades_compradas"] == 7
    assert compra["registrada_por"] == "Dueña Prueba"
    assert compra["recibida_en"] is None
    assert compra["unidades_faltantes"] is None
    assert [linea["subtotal"] for linea in compra["lineas"]] == [60_000, 40_000]
    assert all(linea["cantidad_recibida"] is None for linea in compra["lineas"])
    # La existencia solo cambia con la llegada.
    assert _existencia(duena, labial.id) == 10
    assert _existencia(duena, polvo.id) == 0


# E1 · Llegada completa


def test_hu07_e1_llegada_completa_suma_lo_recibido_a_la_existencia(
    duena: TestClient, productos
) -> None:
    labial, polvo = productos
    compra = _compra(duena, _proveedor_id(productos), (labial.id, 5, 12_000), (polvo.id, 4, 20_000))

    respuesta = _llegada(duena, compra["id"], (labial.id, 5, 5, None), (polvo.id, 4, 4, None))

    assert respuesta.status_code == 200, respuesta.json()
    recibida = respuesta.json()
    assert recibida["estado"] == "recibida"
    assert recibida["recibida_por"] == "Dueña Prueba"
    assert recibida["recibida_en"] is not None
    assert recibida["unidades_aprobadas"] == 9
    assert recibida["unidades_faltantes"] == 0
    assert recibida["unidades_rechazadas"] == 0
    assert _existencia(duena, labial.id) == 15
    assert _existencia(duena, polvo.id) == 4


def test_hu07_e1_el_producto_queda_con_el_precio_de_ese_proveedor(
    duena: TestClient, productos
) -> None:
    labial, polvo = productos
    proveedor_id = _proveedor_id(productos)
    # El labial llega más caro y el polvo no tenía este proveedor.
    compra = _compra(duena, proveedor_id, (labial.id, 2, 14_000), (polvo.id, 1, 18_000))

    _llegada(duena, compra["id"], (labial.id, 2, 2, None), (polvo.id, 1, 1, None))

    labial_ahora = duena.get(f"/api/productos/{labial.id}").json()
    assert labial_ahora["proveedores"] == [
        {
            "proveedor_id": proveedor_id,
            "proveedor_nombre": "Distribuidora Ejemplo",
            "precio_compra": 14_000,
        }
    ]
    assert labial_ahora["precio_compra"] == 14_000
    polvo_ahora = duena.get(f"/api/productos/{polvo.id}").json()
    precios = {p["proveedor_id"]: p["precio_compra"] for p in polvo_ahora["proveedores"]}
    assert precios == {None: 20_000, proveedor_id: 18_000}
    # El de referencia es el más alto.
    assert polvo_ahora["precio_compra"] == 20_000


# E2 · Producto nuevo


def test_hu07_e2_producto_nuevo_queda_con_la_cantidad_recibida(
    duena: TestClient, productos
) -> None:
    proveedor_id = _proveedor_id(productos)
    # Se registra con los datos de HU01 y existencia 0 desde la compra.
    nuevo = duena.post(
        "/api/productos",
        json={
            "nombre": "Delineador líquido",
            "marca": "Marca C",
            "peso": "3 ml",
            "precio_compra": 9_000,
            "valor_venta": 19_000,
            "existencia": 0,
            "proveedor_id": proveedor_id,
            "imagen": PNG_BASE64,
        },
    )
    assert nuevo.status_code == 201
    producto_id = nuevo.json()["id"]
    compra = _compra(duena, proveedor_id, (producto_id, 6, 9_000))

    respuesta = _llegada(duena, compra["id"], (producto_id, 6, 6, None))

    assert respuesta.status_code == 200
    producto = duena.get(f"/api/productos/{producto_id}").json()
    assert producto["existencia"] == 6
    assert producto["agotado"] is False


# E3 · Llegada con faltantes


def test_hu07_e3_suma_solo_lo_recibido_y_registra_los_faltantes(
    duena: TestClient, productos
) -> None:
    labial, _ = productos
    compra = _compra(duena, _proveedor_id(productos), (labial.id, 10, 12_000))

    respuesta = _llegada(duena, compra["id"], (labial.id, 7, 7, None))

    assert respuesta.status_code == 200
    recibida = respuesta.json()
    assert recibida["estado"] == "recibida_con_novedades"
    assert recibida["unidades_faltantes"] == 3
    linea = recibida["lineas"][0]
    assert (linea["cantidad_recibida"], linea["cantidad_faltante"]) == (7, 3)
    assert _existencia(duena, labial.id) == 17


def test_hu07_e3_un_producto_que_no_llego_queda_faltante_completo(
    duena: TestClient, productos
) -> None:
    labial, polvo = productos
    compra = _compra(duena, _proveedor_id(productos), (labial.id, 3, 12_000), (polvo.id, 4, 20_000))

    respuesta = _llegada(duena, compra["id"], (labial.id, 3, 3, None), (polvo.id, 0, 0, None))

    assert respuesta.status_code == 200
    assert respuesta.json()["lineas"][1]["cantidad_faltante"] == 4
    assert _existencia(duena, polvo.id) == 0
    # Lo que no llegó no cambia el precio del proveedor.
    precios = duena.get(f"/api/productos/{polvo.id}").json()["proveedores"]
    assert [p["proveedor_id"] for p in precios] == [None]


# E4 · Producto rechazado en calidad


def test_hu07_e4_lo_rechazado_no_suma_y_queda_registrado_en_la_compra(
    duena: TestClient, productos
) -> None:
    labial, polvo = productos
    compra = _compra(
        duena, _proveedor_id(productos), (labial.id, 10, 12_000), (polvo.id, 5, 20_000)
    )

    respuesta = _llegada(
        duena,
        compra["id"],
        (labial.id, 10, 8, "Dos llegaron con la tapa rota"),
        (polvo.id, 5, 0, "Vencidos"),
    )

    assert respuesta.status_code == 200
    recibida = respuesta.json()
    assert recibida["estado"] == "recibida_con_novedades"
    assert recibida["unidades_rechazadas"] == 7
    labial_linea, polvo_linea = recibida["lineas"]
    assert labial_linea["cantidad_rechazada"] == 2
    assert labial_linea["observaciones"] == "Dos llegaron con la tapa rota"
    assert (polvo_linea["cantidad_rechazada"], polvo_linea["observaciones"]) == (5, "Vencidos")
    assert _existencia(duena, labial.id) == 18
    assert _existencia(duena, polvo.id) == 0


def test_hu07_e4_rechazar_sin_observaciones_no_se_guarda(duena: TestClient, productos) -> None:
    labial, _ = productos
    compra = _compra(duena, _proveedor_id(productos), (labial.id, 10, 12_000))

    respuesta = _llegada(duena, compra["id"], (labial.id, 10, 8, "  "))

    assert respuesta.status_code == 422
    assert _campos(respuesta) == {
        "lineas.0.observaciones": "Cuenta por qué se rechazaron las unidades."
    }
    assert _existencia(duena, labial.id) == 10
    assert duena.get(f"/api/compras/{compra['id']}").json()["estado"] == "por_recibir"


# E5 · Datos inválidos


@pytest.mark.parametrize(
    ("cambio", "campo", "mensaje"),
    [
        ({"cantidad_comprada": 0}, "cantidad_comprada", "La cantidad comprada debe ser mayor a 0."),
        (
            {"cantidad_comprada": -3},
            "cantidad_comprada",
            "La cantidad comprada debe ser mayor a 0.",
        ),
        (
            {"cantidad_comprada": "diez"},
            "cantidad_comprada",
            "La cantidad debe ser un número entero.",
        ),
        ({"cantidad_comprada": 2.5}, "cantidad_comprada", "La cantidad debe ser un número entero."),
        ({"precio_compra": 0}, "precio_compra", "El precio de compra debe ser mayor a $0."),
        ({"precio_compra": -100}, "precio_compra", "El precio de compra debe ser mayor a $0."),
        (
            {"precio_compra": "mil"},
            "precio_compra",
            "El precio de compra debe ser un valor en pesos, sin decimales.",
        ),
    ],
)
def test_hu07_e5_compra_con_cantidad_o_valor_invalido_indica_el_campo(
    duena: TestClient, productos, cambio: dict, campo: str, mensaje: str
) -> None:
    linea = {"producto_id": productos[0].id, "cantidad_comprada": 5, "precio_compra": 12_000}
    linea.update(cambio)

    respuesta = duena.post(
        "/api/compras", json={"proveedor_id": _proveedor_id(productos), "lineas": [linea]}
    )

    assert respuesta.status_code == 422
    assert _campos(respuesta) == {f"lineas.0.{campo}": mensaje}
    assert duena.get("/api/compras").json() == []


@pytest.mark.parametrize(
    ("linea", "campo", "mensaje"),
    [
        ((-1, 0), "cantidad_recibida", "La cantidad no puede ser negativa."),
        (("siete", 0), "cantidad_recibida", "La cantidad debe ser un número entero."),
        ((None, 0), "cantidad_recibida", "Escribe cuántas unidades llegaron."),
        ((5, -2), "cantidad_aprobada", "La cantidad no puede ser negativa."),
        ((5, "x"), "cantidad_aprobada", "La cantidad debe ser un número entero."),
        (
            (11, 11),
            "cantidad_recibida",
            "No pueden llegar más unidades de las compradas (10). "
            "Si llegaron más, regístralas en otra compra.",
        ),
        (
            (7, 8),
            "cantidad_aprobada",
            "No pueden pasar la revisión más unidades de las que llegaron (7).",
        ),
    ],
)
def test_hu07_e5_llegada_con_cantidad_invalida_indica_el_campo_y_no_cambia_nada(
    duena: TestClient, productos, linea: tuple, campo: str, mensaje: str
) -> None:
    labial, _ = productos
    compra = _compra(duena, _proveedor_id(productos), (labial.id, 10, 12_000))
    recibidas, aprobadas = linea

    respuesta = _llegada(duena, compra["id"], (labial.id, recibidas, aprobadas, None))

    assert respuesta.status_code == 422
    assert _campos(respuesta) == {f"lineas.0.{campo}": mensaje}
    assert _existencia(duena, labial.id) == 10
    assert duena.get(f"/api/compras/{compra['id']}").json()["estado"] == "por_recibir"


def test_hu07_e5_compra_sin_proveedor_ni_productos(duena: TestClient) -> None:
    respuesta = duena.post("/api/compras", json={"proveedor_id": None, "lineas": []})

    assert respuesta.status_code == 422
    assert _campos(respuesta) == {
        "proveedor_id": "Elige el proveedor.",
        "lineas": "Agrega al menos un producto a la compra.",
    }


def test_hu07_llegada_sin_ninguna_unidad_no_se_guarda(duena: TestClient, productos) -> None:
    labial, _ = productos
    compra = _compra(duena, _proveedor_id(productos), (labial.id, 10, 12_000))

    respuesta = _llegada(duena, compra["id"], (labial.id, 0, 0, None))

    assert respuesta.status_code == 422
    assert _campos(respuesta) == {"lineas": "Registra al menos una unidad que haya llegado."}


# Casos límite


def test_hu07_la_llegada_se_registra_una_sola_vez(duena: TestClient, productos) -> None:
    labial, _ = productos
    compra = _compra(duena, _proveedor_id(productos), (labial.id, 4, 12_000))
    assert _llegada(duena, compra["id"], (labial.id, 4, 4, None)).status_code == 200

    otra = _llegada(duena, compra["id"], (labial.id, 4, 4, None))

    assert otra.status_code == 409
    assert otra.json()["detail"] == (
        "Esta compra ya se recibió. Si llegaron más productos, regístralos en otra compra."
    )
    assert _existencia(duena, labial.id) == 14


def test_hu07_la_llegada_incluye_todos_los_productos_de_la_compra(
    duena: TestClient, productos
) -> None:
    labial, polvo = productos
    compra = _compra(duena, _proveedor_id(productos), (labial.id, 3, 12_000), (polvo.id, 2, 20_000))

    respuesta = _llegada(duena, compra["id"], (labial.id, 3, 3, None))

    assert respuesta.status_code == 422
    assert _campos(respuesta) == {
        "lineas": "Falta registrar cuántas unidades llegaron de Polvo compacto."
    }


def test_hu07_la_llegada_no_acepta_productos_de_otra_compra(duena: TestClient, productos) -> None:
    labial, polvo = productos
    compra = _compra(duena, _proveedor_id(productos), (labial.id, 3, 12_000))

    respuesta = _llegada(duena, compra["id"], (labial.id, 3, 3, None), (polvo.id, 1, 1, None))

    assert respuesta.status_code == 422
    assert _campos(respuesta) == {"lineas.1.producto_id": "Este producto no está en la compra."}


def test_hu07_compra_no_repite_productos(duena: TestClient, productos) -> None:
    labial, _ = productos

    respuesta = duena.post(
        "/api/compras",
        json={
            "proveedor_id": _proveedor_id(productos),
            "lineas": [
                {"producto_id": labial.id, "cantidad_comprada": 2, "precio_compra": 12_000},
                {"producto_id": labial.id, "cantidad_comprada": 1, "precio_compra": 12_000},
            ],
        },
    )

    assert respuesta.status_code == 422
    assert _campos(respuesta) == {
        "lineas.1.producto_id": (
            "Este producto ya está en la compra. Cambia su cantidad en lugar de repetirlo."
        )
    }


def test_hu07_compra_con_proveedor_o_producto_que_no_existe(duena: TestClient, productos) -> None:
    labial, _ = productos
    sin_proveedor = duena.post(
        "/api/compras",
        json={
            "proveedor_id": 999,
            "lineas": [{"producto_id": labial.id, "cantidad_comprada": 1, "precio_compra": 1}],
        },
    )
    sin_producto = duena.post(
        "/api/compras",
        json={
            "proveedor_id": _proveedor_id(productos),
            "lineas": [{"producto_id": 999, "cantidad_comprada": 1, "precio_compra": 1}],
        },
    )

    assert _campos(sin_proveedor) == {"proveedor_id": "El proveedor no existe."}
    assert _campos(sin_producto) == {"lineas.0.producto_id": "El producto no existe."}


def test_hu07_no_se_compra_un_producto_desactivado(
    duena: TestClient, db: Session, productos
) -> None:
    labial, _ = productos
    duena.post(f"/api/productos/{labial.id}/desactivar")

    respuesta = duena.post(
        "/api/compras",
        json={
            "proveedor_id": _proveedor_id(productos),
            "lineas": [{"producto_id": labial.id, "cantidad_comprada": 1, "precio_compra": 1}],
        },
    )

    assert _campos(respuesta) == {
        "lineas.0.producto_id": (
            "Este producto está desactivado. Reactívalo en Inventario para comprarlo."
        )
    }


def test_hu07_compra_que_no_existe(duena: TestClient) -> None:
    assert duena.get("/api/compras/999").status_code == 404
    respuesta = duena.post(
        "/api/compras/999/llegada",
        json={"lineas": [{"producto_id": 1, "cantidad_recibida": 1, "cantidad_aprobada": 1}]},
    )
    assert respuesta.status_code == 404
    assert respuesta.json()["detail"] == "La compra no existe."


def test_hu07_lista_de_compras_por_estado(duena: TestClient, productos) -> None:
    labial, polvo = productos
    proveedor_id = _proveedor_id(productos)
    primera = _compra(duena, proveedor_id, (labial.id, 2, 12_000))
    segunda = _compra(duena, proveedor_id, (polvo.id, 3, 20_000))
    _llegada(duena, primera["id"], (labial.id, 2, 2, None))

    todas = duena.get("/api/compras").json()
    por_recibir = duena.get("/api/compras?estado=por_recibir").json()
    recibidas = duena.get("/api/compras?estado=recibida").json()

    assert [c["id"] for c in todas] == [segunda["id"], primera["id"]]
    assert [c["id"] for c in por_recibir] == [segunda["id"]]
    assert [c["id"] for c in recibidas] == [primera["id"]]


def test_hu07_compras_exige_sesion(client: TestClient) -> None:
    assert client.get("/api/compras").status_code == 401
    assert client.post("/api/compras", json={}).status_code == 401


def test_hu07_el_contador_tambien_puede_registrar_la_llegada(
    contador: TestClient, productos
) -> None:
    # Los tres roles tienen el mismo acceso; cambia el enfoque del Inicio (decisión de Sergio).
    labial, _ = productos
    compra = _compra(contador, _proveedor_id(productos), (labial.id, 1, 12_000))

    respuesta = _llegada(contador, compra["id"], (labial.id, 1, 1, None))

    assert respuesta.status_code == 200
    assert respuesta.json()["recibida_por"] == "Contador Prueba"


# Aporte al Inicio de la Dueña


def test_hu07_inicio_cuenta_las_compras_por_recibir(duena: TestClient, productos) -> None:
    labial, polvo = productos
    proveedor_id = _proveedor_id(productos)
    llega = _compra(duena, proveedor_id, (labial.id, 1, 12_000))
    _compra(duena, proveedor_id, (polvo.id, 1, 20_000))
    assert duena.get("/api/inicio").json()["compras_por_recibir"] == 2

    _llegada(duena, llega["id"], (labial.id, 1, 1, None))

    assert duena.get("/api/inicio").json()["compras_por_recibir"] == 1
