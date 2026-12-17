"""Reglas del envío del estado de cuenta por WhatsApp (HU12, RN06, ADR 0002)."""

import calendar
from datetime import date, timedelta

DIA_COBRO_MITAD = 15  # RN06: se cobra el 15 y el último día de cada mes

TIPO_QUINCENAL = "quincenal"
TIPO_INDIVIDUAL = "individual"

# Estados de entrega que avisa Meta por el webhook, en el orden en que avanzan.
ENTREGA_ENVIADO = "sent"
ENTREGA_ENTREGADO = "delivered"
ENTREGA_LEIDO = "read"
ENTREGA_FALLIDO = "failed"
ORDEN_ENTREGA = {ENTREGA_ENVIADO: 0, ENTREGA_ENTREGADO: 1, ENTREGA_LEIDO: 2}

# Por qué un cliente con saldo no recibe el envío de la quincena.
MOTIVO_NO_ACEPTA = "no_acepta_whatsapp"


def telefono_e164(telefono: str) -> str:
    """Celular colombiano de 10 dígitos ('300 555 0112') a E.164 sin '+' ('573005550112')."""
    digitos = "".join(c for c in telefono if c.isdigit())
    if digitos.startswith("57") and len(digitos) == 12:
        return digitos
    return f"57{digitos}"


def recibe_estado_de_cuenta(saldo: int) -> bool:
    """HU12 E4: solo se envía el estado de cuenta a quien tiene saldo pendiente."""
    return saldo > 0


def motivo_para_no_enviar(saldo: int, acepta_whatsapp: bool) -> str | None:
    """HU12 E1, E4 y opt-in (ADR 0002): None si se le envía. Al día no se le envía nada y no
    aparece; con saldo pero sin aceptar WhatsApp se salta y se informa (decisión de Sergio)."""
    if not recibe_estado_de_cuenta(saldo):
        return "al_dia"
    if not acepta_whatsapp:
        return MOTIVO_NO_ACEPTA
    return None


MOTIVO_SIN_MOVIMIENTOS = "sin_movimientos"


def motivo_para_no_enviar_a_uno(situacion: str, acepta_whatsapp: bool) -> str | None:
    """HU12 E2, envío manual a un solo cliente. Decisión de Sergio (16 dic 2026): también se le
    envía al cliente al día (saldo $0), para que tenga su paz y salvo; solo se bloquea si nunca
    tuvo movimientos (el estado de cuenta saldría vacío) o si no acepta WhatsApp. El envío de la
    quincena sigue saltando a los que están al día (E4)."""
    if situacion == MOTIVO_SIN_MOVIMIENTOS:
        return MOTIVO_SIN_MOVIMIENTOS
    if not acepta_whatsapp:
        return MOTIVO_NO_ACEPTA
    return None


def ultimo_dia_de_cobro(hoy: date) -> date:
    """RN06: el día de cobro más reciente (hoy incluido): el 15 o el último día del mes."""
    ultimo_del_mes = calendar.monthrange(hoy.year, hoy.month)[1]
    if hoy.day == ultimo_del_mes:
        return hoy
    if hoy.day >= DIA_COBRO_MITAD:
        return hoy.replace(day=DIA_COBRO_MITAD)
    return hoy.replace(day=1) - timedelta(days=1)


def envio_quincenal_pendiente(hoy: date, ultimo_envio_quincenal: date | None) -> bool:
    """Inicio del Contador: desde el día de cobro, hasta que se haga el envío de la quincena."""
    dia_cobro = ultimo_dia_de_cobro(hoy)
    return ultimo_envio_quincenal is None or ultimo_envio_quincenal < dia_cobro


def nuevo_estado_entrega(actual: str, recibido: str) -> str:
    """El webhook puede llegar en desorden: un estado nunca retrocede (leído no vuelve a
    entregado). Fallido siempre se registra."""
    if recibido == ENTREGA_FALLIDO:
        return ENTREGA_FALLIDO
    if recibido not in ORDEN_ENTREGA:
        return actual
    if actual == ENTREGA_FALLIDO:
        return actual
    return recibido if ORDEN_ENTREGA[recibido] > ORDEN_ENTREGA.get(actual, -1) else actual
