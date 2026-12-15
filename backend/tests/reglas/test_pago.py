from datetime import date

from backend.reglas.pago import (
    espera_pago_contado,
    fecha_pago_valida,
    medio_valido,
    pago_contado_completo,
    pago_cuota_completo,
    requiere_comprobante,
    valor_pago_contado,
)


def test_hu04_e4_cuota_se_paga_por_su_valor_exacto():
    assert pago_cuota_completo(50_000, 50_000)
    assert not pago_cuota_completo(49_999, 50_000)
    assert not pago_cuota_completo(50_001, 50_000)


def test_hu04_e5_transferencia_requiere_comprobante():
    assert not requiere_comprobante("efectivo")
    assert requiere_comprobante("transferencia_bancolombia")
    assert requiere_comprobante("transferencia_nequi")


def test_rn04_medios_de_pago():
    assert medio_valido("efectivo")
    assert medio_valido("transferencia_nequi")
    assert not medio_valido("tarjeta")


def test_hu04_e3_fecha_del_pago_no_es_futura():
    hoy = date(2026, 12, 15)
    assert fecha_pago_valida(hoy, hoy)
    assert fecha_pago_valida(date(2026, 12, 1), hoy)
    assert not fecha_pago_valida(date(2026, 12, 16), hoy)


# --- HU09 · Pago de contado -----------------------------------------------------------------


def test_hu09_e1_solo_contado_pendiente_espera_pago():
    assert espera_pago_contado("contado", "pendiente_de_pago")
    assert not espera_pago_contado("contado", "pagado")
    assert not espera_pago_contado("credito", None)


def test_hu09_valor_incluye_envio_solo_si_lo_paga_el_cliente():
    assert valor_pago_contado(25_000, None, 1) == 25_000
    assert valor_pago_contado(25_000, 8_000, 1) == 33_000  # RN03: 1 unidad, paga el cliente
    assert valor_pago_contado(50_000, 8_000, 2) == 50_000  # 2 o más: lo asume la Dueña


def test_hu09_e2_pago_contado_exacto():
    assert pago_contado_completo(50_000, 50_000)
    assert not pago_contado_completo(49_999, 50_000)
    assert not pago_contado_completo(50_001, 50_000)
