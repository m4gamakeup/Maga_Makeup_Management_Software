from datetime import date

import pytest

from backend.reglas.envios import (
    envio_quincenal_pendiente,
    motivo_para_no_enviar,
    motivo_para_no_enviar_a_uno,
    nuevo_estado_entrega,
    telefono_e164,
    ultimo_dia_de_cobro,
)


@pytest.mark.parametrize(
    ("telefono", "esperado"),
    [
        ("3005550112", "573005550112"),
        ("300 555 0112", "573005550112"),
        ("573005550112", "573005550112"),
    ],
)
def test_hu12_telefono_en_e164(telefono, esperado):
    assert telefono_e164(telefono) == esperado


def test_hu12_e4_cliente_al_dia_no_recibe():
    assert motivo_para_no_enviar(0, True) == "al_dia"
    assert motivo_para_no_enviar(85_000, True) is None
    assert motivo_para_no_enviar(85_000, False) == "no_acepta_whatsapp"


@pytest.mark.parametrize(
    ("hoy", "dia_cobro"),
    [
        (date(2026, 12, 15), date(2026, 12, 15)),
        (date(2026, 12, 20), date(2026, 12, 15)),
        (date(2026, 12, 31), date(2026, 12, 31)),
        (date(2027, 1, 3), date(2026, 12, 31)),
        (date(2026, 2, 28), date(2026, 2, 28)),
        (date(2026, 2, 27), date(2026, 2, 15)),
    ],
)
def test_hu12_e1_ultimo_dia_de_cobro(hoy, dia_cobro):
    assert ultimo_dia_de_cobro(hoy) == dia_cobro


def test_hu12_e1_envio_quincenal_pendiente_hasta_que_se_haga():
    assert envio_quincenal_pendiente(date(2026, 12, 15), None)
    assert envio_quincenal_pendiente(date(2026, 12, 16), date(2026, 11, 30))
    assert not envio_quincenal_pendiente(date(2026, 12, 16), date(2026, 12, 15))
    assert not envio_quincenal_pendiente(date(2026, 12, 14), date(2026, 11, 30))


def test_hu12_estado_de_entrega_no_retrocede():
    assert nuevo_estado_entrega("sent", "delivered") == "delivered"
    assert nuevo_estado_entrega("read", "delivered") == "read"
    assert nuevo_estado_entrega("delivered", "failed") == "failed"
    assert nuevo_estado_entrega("failed", "read") == "failed"
    assert nuevo_estado_entrega("sent", "otro") == "sent"


def test_hu12_e2_envio_a_uno_tambien_al_dia():
    """Decisión de Sergio (16 dic 2026): el envío manual a un cliente sale aunque esté al día."""
    assert motivo_para_no_enviar_a_uno("al_dia", True) is None
    assert motivo_para_no_enviar_a_uno("con_saldo", True) is None
    assert motivo_para_no_enviar_a_uno("sin_movimientos", True) == "sin_movimientos"
    assert motivo_para_no_enviar_a_uno("al_dia", False) == "no_acepta_whatsapp"
