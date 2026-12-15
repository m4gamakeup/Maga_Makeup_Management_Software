"""Pruebas unitarias de las reglas de la compra y de la llegada de productos (HU07)."""

from backend.reglas.compras import (
    APROBADAS_DE_MAS,
    ESTADO_CON_NOVEDADES,
    ESTADO_RECIBIDA,
    OBSERVACIONES_OBLIGATORIAS,
    RECIBIDAS_DE_MAS,
    LineaLlegada,
    error_en_linea_de_llegada,
    estado_tras_llegada,
    llegada_vacia,
    primer_repetido,
    total_compra,
    unidades_faltantes,
    unidades_que_suben,
    unidades_rechazadas,
)

# E1 · Llegada completa


def test_hu07_e1_llegada_completa_y_aprobada_queda_recibida() -> None:
    lineas = [
        LineaLlegada(comprada=5, recibida=5, aprobada=5),
        LineaLlegada(comprada=2, recibida=2, aprobada=2),
    ]
    assert estado_tras_llegada(lineas) == ESTADO_RECIBIDA


def test_hu07_e1_suben_al_inventario_las_unidades_aprobadas() -> None:
    assert unidades_que_suben(aprobada=5) == 5
    assert error_en_linea_de_llegada(5, 5, 5, None) is None


# E3 · Llegada con faltantes


def test_hu07_e3_faltan_las_unidades_compradas_que_no_llegaron() -> None:
    assert unidades_faltantes(comprada=10, recibida=7) == 3
    assert unidades_faltantes(comprada=10, recibida=10) == 0
    # Un producto que no llegó: faltan todas.
    assert unidades_faltantes(comprada=4, recibida=0) == 4


def test_hu07_e3_con_faltantes_la_compra_se_cierra_con_novedades() -> None:
    lineas = [
        LineaLlegada(comprada=10, recibida=7, aprobada=7),
        LineaLlegada(comprada=2, recibida=2, aprobada=2),
    ]
    assert estado_tras_llegada(lineas) == ESTADO_CON_NOVEDADES


# E4 · Producto rechazado en calidad


def test_hu07_e4_rechazadas_son_las_que_llegaron_y_no_pasaron_la_revision() -> None:
    assert unidades_rechazadas(recibida=10, aprobada=8) == 2
    assert unidades_rechazadas(recibida=5, aprobada=0) == 5
    assert unidades_rechazadas(recibida=5, aprobada=5) == 0


def test_hu07_e4_solo_suben_las_aprobadas_aunque_lleguen_mas() -> None:
    assert unidades_que_suben(aprobada=8) == 8
    assert unidades_que_suben(aprobada=0) == 0


def test_hu07_e4_rechazar_unidades_pide_observaciones() -> None:
    assert error_en_linea_de_llegada(10, 10, 8, None) == (
        "observaciones",
        OBSERVACIONES_OBLIGATORIAS,
    )
    assert error_en_linea_de_llegada(10, 10, 8, "   ") == (
        "observaciones",
        OBSERVACIONES_OBLIGATORIAS,
    )
    assert error_en_linea_de_llegada(10, 10, 8, "Dos llegaron rotos") is None


def test_hu07_e4_con_rechazadas_la_compra_se_cierra_con_novedades() -> None:
    lineas = [LineaLlegada(comprada=5, recibida=5, aprobada=0)]
    assert estado_tras_llegada(lineas) == ESTADO_CON_NOVEDADES


# E5 · Datos inválidos (lo que depende de la compra; tipos y negativos los revisa el esquema)


def test_hu07_e5_no_pueden_llegar_mas_unidades_de_las_compradas() -> None:
    assert error_en_linea_de_llegada(10, 11, 11, None) == (
        "cantidad_recibida",
        RECIBIDAS_DE_MAS.format(compradas=10),
    )


def test_hu07_e5_no_se_aprueban_mas_unidades_de_las_que_llegaron() -> None:
    assert error_en_linea_de_llegada(10, 7, 8, None) == (
        "cantidad_aprobada",
        APROBADAS_DE_MAS.format(recibidas=7),
    )


def test_hu07_llegada_sin_ninguna_unidad_no_es_llegada() -> None:
    assert llegada_vacia([0, 0])
    assert not llegada_vacia([0, 3])


# Registrar la compra


def test_hu07_total_de_la_compra_es_cantidad_por_precio() -> None:
    assert total_compra([(5, 12_000), (2, 20_000)]) == 100_000
    assert total_compra([]) == 0


def test_hu07_producto_repetido_en_la_compra() -> None:
    assert primer_repetido([3, 5, 3]) == 2
    assert primer_repetido([3, 5]) is None
