"""Reglas del proveedor (HU06)."""

from backend.reglas.proveedor import (
    PRODUCTO_REPETIDO,
    error_en_productos_ofrecidos,
    normalizar_telefono_proveedor,
    productos_que_quedarian_sin_precio,
    telefono_proveedor_valido,
)


def test_hu06_e3_telefono_celular_o_fijo_de_medellin():
    assert telefono_proveedor_valido("3001234567")
    assert telefono_proveedor_valido("6044445566")
    assert not telefono_proveedor_valido("6014445566")  # fijo de Bogotá
    assert not telefono_proveedor_valido("4445566")  # fijo sin indicativo
    assert not telefono_proveedor_valido("300123456")
    assert not telefono_proveedor_valido("")


def test_hu06_e2_telefono_se_normaliza_para_detectar_duplicados():
    assert normalizar_telefono_proveedor("+57 300 123 4567") == "3001234567"
    assert normalizar_telefono_proveedor("(604) 444-55.66") == "6044445566"


def test_hu06_e1_productos_que_ofrece_son_opcionales_y_sin_repetir():
    assert error_en_productos_ofrecidos([]) is None
    assert error_en_productos_ofrecidos([1, 2]) is None
    assert error_en_productos_ofrecidos([1, 1]) == PRODUCTO_REPETIDO


def test_hu06_editar_no_deja_un_producto_sin_precio_de_compra():
    assert productos_que_quedarian_sin_precio([1, 2], {1: 1, 2: 2}) == [1]
    assert productos_que_quedarian_sin_precio([2], {1: 1, 2: 2}) == []
