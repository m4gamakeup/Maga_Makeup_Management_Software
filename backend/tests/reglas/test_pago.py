from datetime import date

from backend.reglas.pago import (
    fecha_pago_valida,
    medio_valido,
    pago_cuota_completo,
    requiere_comprobante,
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
