"""HU08 · Reglas del despacho: pago (E3), existencias (E4), condiciones (E5) y envío (RN03)."""

from datetime import UTC, datetime

from backend.reglas.despacho import (
    FALTA_CUOTA_INICIAL,
    FALTA_PAGO_CONTADO,
    LineaDespacho,
    condiciones_faltantes,
    costo_envio_del_pedido,
    envio_que_paga_el_cliente,
    estado_tras_despacho,
    listo_para_despachar,
    pago_pendiente,
    productos_sin_existencia,
    se_puede_despachar,
    se_puede_entregar,
)

FECHA = datetime(2026, 12, 16, 15, 0, tzinfo=UTC)


def test_hu08_e1_domicilio_sale_despachado_y_bodega_queda_listo():
    assert estado_tras_despacho("domicilio") == "despachado"
    assert estado_tras_despacho("bodega") == "listo_para_recoger"


def test_hu08_e1_envio_lo_paga_el_cliente_solo_con_menos_de_2_unidades():
    assert envio_que_paga_el_cliente("domicilio", 8_000, 1) == 8_000
    assert envio_que_paga_el_cliente("domicilio", 8_000, 2) == 0


def test_hu08_e2_bodega_no_cobra_envio():
    assert costo_envio_del_pedido("bodega", 8_000) == 0
    assert envio_que_paga_el_cliente("bodega", 8_000, 1) == 0


def test_hu08_e3_pago_pendiente():
    assert (
        pago_pendiente("contado", 50_000, "registrado", "pendiente_de_pago") == FALTA_PAGO_CONTADO
    )
    assert pago_pendiente("contado", 50_000, "registrado", "pagado") is None
    assert (
        pago_pendiente("credito", 150_000, "esperando_cuota_inicial", None) == FALTA_CUOTA_INICIAL
    )
    assert (
        pago_pendiente("credito", 150_000, "cuota_inicial_por_fijar", None) == FALTA_CUOTA_INICIAL
    )
    assert pago_pendiente("credito", 150_000, "cuota_inicial_abonada", None) is None
    assert pago_pendiente("credito", 150_000, "autorizado", None) is None
    assert pago_pendiente("credito", 99_999, "registrado", None) is None


def test_hu08_e4_productos_sin_existencia():
    lineas = [
        LineaDespacho(1, "Labial", cantidad=3, existencia=3),
        LineaDespacho(2, "Polvo", cantidad=2, existencia=0),
    ]
    (faltante,) = productos_sin_existencia(lineas)
    assert (faltante.nombre, faltante.faltan) == ("Polvo", 2)


def test_hu08_e5_condiciones_faltantes():
    assert condiciones_faltantes(None, None, None, None).keys() == {
        "modalidad_entrega",
        "fecha_entrega_acordada",
    }
    assert condiciones_faltantes("domicilio", FECHA, "  ", None).keys() == {
        "direccion_entrega",
        "costo_envio",
    }
    assert condiciones_faltantes("domicilio", FECHA, "Calle 10", 0) == {}
    assert condiciones_faltantes("bodega", FECHA, None, None) == {}


def test_hu08_desde_que_estados_se_despacha_y_se_entrega():
    assert se_puede_despachar("registrado") and se_puede_despachar("autorizado")
    assert not se_puede_despachar("despachado") and not se_puede_despachar("cerrado")
    assert se_puede_entregar("despachado") and se_puede_entregar("listo_para_recoger")
    assert not se_puede_entregar("registrado")


def test_hu08_listo_para_despachar_exige_pago_existencias_y_condiciones():
    lineas = [LineaDespacho(1, "Labial", cantidad=1, existencia=5)]
    listo = dict(
        estado="registrado",
        modalidad_pago="credito",
        total=25_000,
        estado_pago=None,
        lineas=lineas,
        modalidad_entrega="bodega",
        fecha_entrega_acordada=FECHA,
        direccion_entrega=None,
        costo_envio=None,
    )
    assert listo_para_despachar(**listo)
    assert not listo_para_despachar(**(listo | {"fecha_entrega_acordada": None}))
    assert not listo_para_despachar(
        **(listo | {"lineas": [LineaDespacho(1, "Labial", cantidad=6, existencia=5)]})
    )
    assert not listo_para_despachar(
        **(listo | {"modalidad_pago": "contado", "estado_pago": "pendiente_de_pago"})
    )
    assert not listo_para_despachar(**(listo | {"estado": "despachado"}))
