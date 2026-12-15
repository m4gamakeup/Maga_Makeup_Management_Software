"""HU05 · Reglas de la autorización de la compra al proveedor."""

from backend.reglas.autorizacion import (
    AVISO_ESPERANDO_CUOTA,
    Faltante,
    LineaCompra,
    PrecioProveedor,
    agrupar_por_proveedor,
    aviso_autorizacion,
    aviso_sin_proveedor,
    proveedor_mas_barato,
    puede_autorizar,
)


def test_hu05_e1_sin_cuota_se_autoriza_registrado():
    assert puede_autorizar("contado", 300_000, "registrado", True)
    assert puede_autorizar("credito", 99_999, "registrado", True)


def test_hu05_e1_no_se_autoriza_sin_faltantes():
    assert not puede_autorizar("contado", 50_000, "registrado", False)


def test_hu05_e2_credito_desde_100000_solo_con_cuota_abonada():
    assert puede_autorizar("credito", 100_000, "cuota_inicial_abonada", True)
    assert not puede_autorizar("credito", 100_000, "esperando_cuota_inicial", True)
    assert not puede_autorizar("credito", 100_000, "cuota_inicial_por_fijar", True)
    assert not puede_autorizar("credito", 100_000, "registrado", True)


def test_hu05_no_se_vuelve_a_autorizar():
    assert not puede_autorizar("contado", 50_000, "autorizado", True)
    assert not puede_autorizar("credito", 150_000, "entregado", True)


def test_hu05_e3_aviso_mientras_espera_la_cuota():
    assert aviso_autorizacion("cuota_inicial_por_fijar", True) == AVISO_ESPERANDO_CUOTA
    assert aviso_autorizacion("esperando_cuota_inicial", True) == AVISO_ESPERANDO_CUOTA
    assert aviso_autorizacion("esperando_cuota_inicial", False) is None
    assert aviso_autorizacion("autorizado", True) is None


def test_hu05_proveedor_mas_barato_ignora_precios_sin_proveedor():
    precios = [PrecioProveedor(None, 1_000), PrecioProveedor(3, 9_000), PrecioProveedor(2, 7_000)]
    assert proveedor_mas_barato(precios) == PrecioProveedor(2, 7_000)
    assert proveedor_mas_barato([PrecioProveedor(None, 1_000)]) is None
    assert proveedor_mas_barato([]) is None


def test_hu05_empate_de_precio_gana_el_menor_id():
    assert proveedor_mas_barato([PrecioProveedor(5, 7_000), PrecioProveedor(2, 7_000)]) == (
        PrecioProveedor(2, 7_000)
    )


def test_hu05_agrupar_por_proveedor():
    compras, sin = agrupar_por_proveedor(
        [
            Faltante(1, "Rubor", 2, (PrecioProveedor(10, 7_000), PrecioProveedor(11, 9_000))),
            Faltante(2, "Sombra", 1, (PrecioProveedor(11, 5_000),)),
            Faltante(3, "Polvo", 4, (PrecioProveedor(None, 20_000),)),
            Faltante(4, "Labial", 0, (PrecioProveedor(10, 12_000),)),
        ]
    )
    assert compras == {10: [LineaCompra(1, 2, 7_000)], 11: [LineaCompra(2, 1, 5_000)]}
    assert sin == ["Polvo"]


def test_hu05_aviso_sin_proveedor():
    assert aviso_sin_proveedor([]) is None
    assert aviso_sin_proveedor(["Polvo"]) == (
        "Compra autorizada, pero Polvo no tiene proveedor: regístrala a mano en Compras."
    )
    assert "Polvo, Rubor y Sombra no tiene" in aviso_sin_proveedor(["Polvo", "Rubor", "Sombra"])
