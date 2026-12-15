"""Abonos (HU14): registrar un pago a una deuda y bajar su saldo (RN04, RN05).

Cada abono va contra UNA deuda (decisión de Magdiel, 14 dic 2026; la pantalla sugiere la más
antigua). Todo pasa en una transacción con la deuda bloqueada, para que dos abonos al mismo
tiempo no dejen el saldo negativo ni se pisen.
"""

from collections.abc import Iterable
from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.modelos import Abono, Deuda, User
from backend.reglas.cartera import (
    ESTADO_DEUDA_ABIERTA,
    ESTADO_DEUDA_CERRADA,
    ESTADO_PEDIDO_CERRADO,
    cerrar_deuda_ahora,
    cerrar_pedido_al_saldar,
    deuda_saldada,
    saldo_cliente,
    saldo_tras_abono,
    validar_abono,
)
from backend.schemas.cartera import AbonoNuevo, AbonoRegistrado, AbonoSalida
from backend.servicios.errores import Conflicto, ErrorCampo, NoEncontrado

DEUDA_NO_EXISTE = "La deuda no existe."
DEUDA_CERRADA = "La deuda ya está cerrada: no recibe abonos."
ESTADO_ABIERTA = "abierta"


def registrar_abono(
    session: Session, deuda_id: int, datos: AbonoNuevo, documento_usuario: str
) -> AbonoRegistrado:
    """Registra el abono y baja el saldo de la deuda (E1). Rechaza abonos que superan el saldo
    (E4) y, si el saldo queda en $0, inicia el cierre de la deuda (E3, HU16)."""
    deuda = session.scalar(select(Deuda).where(Deuda.id == deuda_id).with_for_update(of=Deuda))
    if deuda is None:
        raise NoEncontrado(DEUDA_NO_EXISTE)
    if deuda.estado != ESTADO_ABIERTA:
        raise Conflicto("deuda", DEUDA_CERRADA)

    motivo = validar_abono(datos.valor, deuda.saldo)
    if motivo:
        raise ErrorCampo("valor", motivo)

    saldo_anterior = deuda.saldo
    abono = Abono(
        deuda_id=deuda.id,
        valor=datos.valor,
        medio=datos.medio,
        comprobante=datos.comprobante,
        registrado_por=session.scalar(select(User.id).where(User.document == documento_usuario)),
    )
    session.add(abono)
    deuda.saldo = saldo_tras_abono(saldo_anterior, datos.valor)
    session.flush()

    saldada = deuda_saldada(deuda.saldo)
    if saldada:
        al_saldar_deuda(session, deuda)

    session.commit()
    session.refresh(abono)
    return AbonoRegistrado(
        abono=a_salida(abono),
        deuda_id=deuda.id,
        pedido_id=deuda.pedido_id,
        saldo_anterior=saldo_anterior,
        saldo=deuda.saldo,
        saldada=saldada,
        deuda_cerrada=deuda.estado == ESTADO_DEUDA_CERRADA,
        pedido_cerrado=deuda.pedido.estado == ESTADO_PEDIDO_CERRADO,
        saldo_cliente=_saldo_del_cliente(session, deuda.cliente_id),
    )


def al_saldar_deuda(session: Session, deuda: Deuda) -> None:
    """HU16 (RN08): HU14 lo llama dentro de la transacción del abono cuando el saldo de la deuda
    llega a $0 (E3). Cierra la deuda y, si el pedido ya se entregó, lo pasa a Cerrado (E1, E2).
    Si aún no se entrega, el pedido sigue su camino y se cierra al entregarse (E5, ver
    `al_cambiar_estado`).

    El cliente sale de la lista de deudores sin hacer nada más: la lista se arma con las deudas
    abiertas con saldo (HU13), así que sale si ya no debe nada (E1) y sigue con el saldo de las
    demás si le quedan (E2). No hace commit: lo hace `registrar_abono`.
    """
    if not cerrar_deuda_ahora(deuda.estado, deuda.saldo):
        return
    deuda.estado = ESTADO_DEUDA_CERRADA
    deuda.cerrada_en = datetime.now(UTC)
    if cerrar_pedido_al_saldar(deuda.pedido.estado):
        deuda.pedido.estado = ESTADO_PEDIDO_CERRADO
    session.flush()


def _saldo_del_cliente(session: Session, cliente_id: int) -> int:
    """Lo que el cliente sigue debiendo en todas sus deudas abiertas (RN07)."""
    saldos = session.scalars(
        select(Deuda.saldo).where(
            Deuda.cliente_id == cliente_id, Deuda.estado == ESTADO_DEUDA_ABIERTA
        )
    )
    return saldo_cliente(saldos)


def a_salida(abono: Abono) -> AbonoSalida:
    return AbonoSalida(
        id=abono.id,
        valor=abono.valor,
        fecha=abono.registrado_en,
        medio=abono.medio,
        comprobante=abono.comprobante,
    )


def abonos_por_deuda(session: Session, deuda_ids: Iterable[int]) -> dict[int, list[AbonoSalida]]:
    """Abonos de cada deuda, del más antiguo al más reciente (estado de cuenta, HU11 y RN07)."""
    ids = list(deuda_ids)
    resultado: dict[int, list[AbonoSalida]] = {i: [] for i in ids}
    if not ids:
        return resultado
    consulta = select(Abono).where(Abono.deuda_id.in_(ids)).order_by(Abono.registrado_en, Abono.id)
    for abono in session.scalars(consulta):
        resultado[abono.deuda_id].append(a_salida(abono))
    return resultado
