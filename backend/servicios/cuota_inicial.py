"""Cuota inicial (HU04): fijarla después de registrar el pedido y registrar su pago.

Pagar la cuota cambia varias tablas en una sola transacción (CLAUDE.md, Servicios): guarda el
pago, pasa el pedido a Cuota Inicial Abonada y crea la deuda por el saldo (HU10) con el punto
único `al_cambiar_estado`. O queda todo o no queda nada.
"""

from datetime import date, datetime, time

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.modelos import Pago, Pedido, User
from backend.reglas.cartera import ESTADO_CUOTA_INICIAL_ABONADA
from backend.reglas.pago import (
    TIPO_CUOTA_INICIAL,
    fecha_pago_valida,
    pago_cuota_completo,
    requiere_comprobante,
)
from backend.reglas.pedido import (
    ESTADO_ESPERANDO_CUOTA,
    puede_fijar_cuota,
    requiere_cuota_inicial,
)
from backend.schemas.pedidos import (
    CuotaInicialNueva,
    PagoCuotaNuevo,
    PagoCuotaSalida,
    PagoSalida,
)
from backend.servicios.cartera import al_cambiar_estado
from backend.servicios.errores import Conflicto, ErrorCampo, NoEncontrado
from backend.servicios.estado_cuenta_pdf import HORA_COLOMBIA
from backend.servicios.pedidos import a_salida

PEDIDO_NO_EXISTE = "El pedido no existe."
NO_REQUIERE_CUOTA = (
    "Este pedido no requiere cuota inicial: solo los pedidos a crédito desde $100.000."
)
CUOTA_YA_PAGADA = "La cuota inicial de este pedido ya se pagó; no se puede cambiar."
NO_ESPERA_PAGO = "Este pedido no está esperando el pago de la cuota inicial."
PAGO_INCOMPLETO = "La cuota inicial se paga en un solo pago por su valor completo ({cuota})."
FECHA_FUTURA = "La fecha del pago no puede ser posterior a hoy."
FALTA_COMPROBANTE = "Escribe el número de comprobante de la transferencia."


def _pesos(valor: int) -> str:
    """$50.000, como en los mensajes de los escenarios."""
    return f"${valor:,}".replace(",", ".")


def _pedido(session: Session, pedido_id: int) -> Pedido:
    pedido = session.get(Pedido, pedido_id)
    if pedido is None:
        raise NoEncontrado(PEDIDO_NO_EXISTE)
    return pedido


def fijar_cuota_inicial(session: Session, pedido_id: int, datos: CuotaInicialNueva) -> Pedido:
    """HU04 E1, E2: guarda la cuota y deja el pedido Esperando cuota inicial (su pago).

    Sirve para fijarla (desde Cuota inicial por fijar) o corregirla mientras no se haya pagado.
    El rango ($10.000–$100.000) ya lo validó el esquema con `cuota_inicial_valida`.
    """
    pedido = _pedido(session, pedido_id)
    if not requiere_cuota_inicial(pedido.modalidad_pago, pedido.total):
        raise Conflicto("cuota_inicial", NO_REQUIERE_CUOTA)
    if not puede_fijar_cuota(pedido.estado):
        raise Conflicto("cuota_inicial", CUOTA_YA_PAGADA)
    pedido.cuota_inicial = datos.cuota_inicial
    pedido.estado = ESTADO_ESPERANDO_CUOTA
    session.commit()
    session.refresh(pedido)
    return pedido


def _fecha_del_pago(fecha: date, ahora: datetime) -> datetime:
    """El pago de hoy queda con la hora en que se registra; uno de un día anterior, al mediodía
    de ese día en hora de Colombia. Así el estado de cuenta lo ordena después de la compra."""
    if fecha == ahora.date():
        return ahora
    return datetime.combine(fecha, time(12), tzinfo=HORA_COLOMBIA)


def registrar_pago_cuota(
    session: Session,
    pedido_id: int,
    datos: PagoCuotaNuevo,
    documento_usuario: str,
    ahora: datetime | None = None,
) -> PagoCuotaSalida:
    """HU04 E3 a E5: registra el pago completo de la cuota, pasa el pedido a Cuota Inicial
    Abonada y genera la deuda por el saldo (HU10), todo en la misma transacción."""
    pedido = _pedido(session, pedido_id)
    if pedido.estado != ESTADO_ESPERANDO_CUOTA or pedido.cuota_inicial is None:
        raise Conflicto("pedido", NO_ESPERA_PAGO)

    ahora = (ahora or datetime.now(HORA_COLOMBIA)).astimezone(HORA_COLOMBIA)
    if not pago_cuota_completo(datos.valor, pedido.cuota_inicial):
        raise ErrorCampo("valor", PAGO_INCOMPLETO.format(cuota=_pesos(pedido.cuota_inicial)))
    if not fecha_pago_valida(datos.fecha, ahora.date()):
        raise ErrorCampo("fecha", FECHA_FUTURA)
    if requiere_comprobante(datos.medio) and not datos.comprobante:
        raise ErrorCampo("comprobante", FALTA_COMPROBANTE)

    pago = Pago(
        pedido_id=pedido.id,
        tipo=TIPO_CUOTA_INICIAL,
        valor=datos.valor,
        fecha=_fecha_del_pago(datos.fecha, ahora),
        medio=datos.medio,
        comprobante=datos.comprobante if requiere_comprobante(datos.medio) else None,
        registrado_por=session.scalar(select(User.id).where(User.document == documento_usuario)),
    )
    session.add(pago)
    # Punto único de HU10: cambia el estado y crea la deuda (saldo = total + envío − cuota).
    deuda = al_cambiar_estado(session, pedido, ESTADO_CUOTA_INICIAL_ABONADA)
    session.commit()
    session.refresh(pedido)
    return PagoCuotaSalida(
        pedido=a_salida(pedido),
        pago=PagoSalida(
            id=pago.id,
            pedido_id=pago.pedido_id,
            tipo=pago.tipo,
            valor=pago.valor,
            fecha=pago.fecha,
            medio=pago.medio,  # type: ignore[arg-type]
            comprobante=pago.comprobante,
        ),
        saldo_deuda=deuda.saldo if deuda is not None else 0,
    )
