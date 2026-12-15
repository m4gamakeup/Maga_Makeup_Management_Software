"""HU10 · Reglas de cartera y de envío: cuándo nace la deuda y con qué saldo.
HU11 · Cómo se lee el estado de cuenta del cliente.
HU13 · Quién está en la lista de deudores."""

import pytest

from backend.reglas.cartera import (
    AL_DIA,
    CON_SALDO,
    SIN_MOVIMIENTOS,
    cerrar_deuda_ahora,
    cerrar_pedido_al_entregar,
    cerrar_pedido_al_saldar,
    deuda_saldada,
    es_deudor,
    genera_deuda,
    medio_valido,
    momento_de_deuda,
    requiere_comprobante,
    saldo_cliente,
    saldo_inicial,
    saldo_tras_abono,
    situacion_estado_cuenta,
    validar_abono,
    valor_compra,
)
from backend.reglas.envio import envio_a_cargo_del_cliente, envio_cargado_al_cliente


def test_hu10_e1_credito_menor_100000_genera_deuda_al_entregar():
    assert momento_de_deuda("credito", 99_999) == "entregado"
    assert genera_deuda("credito", 99_999, "entregado")
    assert not genera_deuda("credito", 99_999, "despachado")
    assert not genera_deuda("credito", 99_999, "cuota_inicial_abonada")


def test_hu10_e2_credito_desde_100000_genera_deuda_al_pagar_cuota():
    # RN01: el umbral es inclusive.
    assert momento_de_deuda("credito", 100_000) == "cuota_inicial_abonada"
    assert genera_deuda("credito", 100_000, "cuota_inicial_abonada")
    assert not genera_deuda("credito", 150_000, "entregado")


def test_hu10_e2_saldo_es_total_menos_cuota():
    assert saldo_inicial(146_000, cuota_inicial=30_000) == 116_000


def test_hu10_e2_cuota_igual_al_total_deja_saldo_cero():
    assert saldo_inicial(100_000, cuota_inicial=100_000) == 0


@pytest.mark.parametrize("total", [5_000, 99_999, 100_000, 500_000])
def test_hu10_e4_pedido_de_contado_nunca_genera_deuda(total):
    assert momento_de_deuda("contado", total) is None
    for estado in ("entregado", "cuota_inicial_abonada", "cerrado"):
        assert not genera_deuda("contado", total, estado)


def test_hu10_e5_saldo_del_cliente_suma_sus_deudas_abiertas():
    assert saldo_cliente([50_000, 116_000]) == 166_000
    assert saldo_cliente([]) == 0


def test_hu10_envio_con_menos_de_2_unidades_lo_paga_el_cliente():
    assert envio_a_cargo_del_cliente(1)
    assert envio_cargado_al_cliente(8_000, 1) == 8_000
    assert saldo_inicial(60_000, envio_cargado=8_000) == 68_000


def test_hu10_envio_con_2_o_mas_unidades_lo_asume_la_duena():
    assert not envio_a_cargo_del_cliente(2)
    assert envio_cargado_al_cliente(8_000, 2) == 0
    assert envio_cargado_al_cliente(8_000, 5) == 0


def test_hu10_sin_costo_de_envio_no_se_carga_nada():
    assert envio_cargado_al_cliente(None, 1) == 0
    assert envio_cargado_al_cliente(0, 1) == 0


# --- HU11 · Estado de cuenta -----------------------------------------------------------------


def test_hu11_e1_valor_de_la_compra_incluye_el_envio_cargado():
    assert valor_compra(25_000, 8_000) == 33_000
    assert valor_compra(138_000) == 138_000


def test_hu11_e1_cliente_con_saldo():
    assert situacion_estado_cuenta(cantidad_deudas=2, saldo_total=141_000) == CON_SALDO


def test_hu11_e3_cliente_al_dia_cuando_todas_sus_deudas_estan_en_cero():
    assert situacion_estado_cuenta(cantidad_deudas=3, saldo_total=0) == AL_DIA


def test_hu11_e4_cliente_sin_movimientos_cuando_nunca_tuvo_deudas():
    assert situacion_estado_cuenta(cantidad_deudas=0, saldo_total=0) == SIN_MOVIMIENTOS


# --- HU14 · Abonos (RN04, RN05) ------------------------------------------------------------------


def test_hu14_e1_saldo_nuevo_es_saldo_anterior_menos_abono():
    assert saldo_tras_abono(63_000, 20_000) == 43_000


def test_hu14_e1_abono_entre_cero_y_el_saldo_es_valido():
    assert validar_abono(1, 63_000) is None
    assert validar_abono(62_999, 63_000) is None


def test_hu14_e2_solo_efectivo_o_transferencia_bancolombia_o_nequi():
    assert all(
        medio_valido(m) for m in ("efectivo", "transferencia_bancolombia", "transferencia_nequi")
    )
    assert not medio_valido("tarjeta")
    assert requiere_comprobante("transferencia_nequi")
    assert not requiere_comprobante("efectivo")


def test_hu14_e3_abono_igual_al_saldo_salda_la_deuda():
    assert validar_abono(63_000, 63_000) is None
    assert deuda_saldada(saldo_tras_abono(63_000, 63_000))
    assert not deuda_saldada(1)


def test_hu14_e4_abono_cero_negativo_o_mayor_al_saldo_se_rechaza():
    assert validar_abono(0, 63_000) == "El abono debe ser mayor a $0."
    assert validar_abono(-1, 63_000) == "El abono debe ser mayor a $0."
    assert validar_abono(63_001, 63_000) == (
        "El abono no puede ser mayor que el saldo pendiente ($ 63.000)."
    )


def test_hu15_e3_movimientos_por_fecha_con_saldo_acumulado():
    from datetime import UTC, datetime

    from backend.reglas.cartera import Movimiento, movimientos_con_saldo

    dia = lambda d: datetime(2026, 12, d, tzinfo=UTC)  # noqa: E731
    resultado = movimientos_con_saldo(
        [
            Movimiento(dia(9), "abono", 1, 1, 10_000, id=1),
            Movimiento(dia(1), "compra", 1, 1, 150_000),
            Movimiento(dia(5), "compra", 2, 2, 40_000),
            Movimiento(dia(1), "cuota_inicial", 1, 1, 50_000),
        ]
    )

    assert [(m.tipo, m.pedido_id, saldo) for m, saldo in resultado] == [
        ("compra", 1, 150_000),
        ("cuota_inicial", 1, 100_000),  # misma fecha que su compra: va después
        ("compra", 2, 140_000),
        ("abono", 1, 130_000),
    ]


def test_hu15_e1_abono_y_cuota_restan_y_la_compra_suma():
    from backend.reglas.cartera import es_cargo

    assert es_cargo("compra")
    assert not es_cargo("abono")
    assert not es_cargo("cuota_inicial")


@pytest.mark.parametrize(("saldo_total", "esperado"), [(1, True), (88_000, True), (0, False)])
def test_hu13_e1_cliente_es_deudor_solo_con_saldo_mayor_a_cero(saldo_total, esperado):
    assert es_deudor(saldo_total) is esperado


# --- HU16 · Cierre de deuda (RN08) ------------------------------------------------------------


def test_hu16_e1_deuda_abierta_en_cero_se_cierra():
    assert cerrar_deuda_ahora("abierta", 0)


def test_hu16_e3_deuda_con_saldo_no_se_cierra():
    assert not cerrar_deuda_ahora("abierta", 1)


def test_hu16_deuda_ya_cerrada_no_se_vuelve_a_cerrar():
    assert not cerrar_deuda_ahora("cerrada", 0)


def test_hu16_e1_pedido_entregado_se_cierra_al_saldar():
    assert cerrar_pedido_al_saldar("entregado")


@pytest.mark.parametrize(
    "estado", ["cuota_inicial_abonada", "autorizado", "despachado", "listo_para_recoger"]
)
def test_hu16_e5_pedido_sin_entregar_no_se_cierra_al_saldar(estado):
    assert not cerrar_pedido_al_saldar(estado)


def test_hu16_e5_al_entregar_con_deuda_cerrada_el_pedido_se_cierra():
    assert cerrar_pedido_al_entregar("cerrada")


@pytest.mark.parametrize("estado", ["abierta", None])
def test_hu16_e5_al_entregar_con_deuda_abierta_o_sin_deuda_no_se_cierra(estado):
    assert not cerrar_pedido_al_entregar(estado)
