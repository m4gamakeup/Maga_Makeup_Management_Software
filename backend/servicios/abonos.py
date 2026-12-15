"""Abonos (HU14): registrar un pago a una deuda y bajar su saldo (RN04, RN05).

Cada abono va contra UNA deuda (decisión de Magdiel, 14 dic 2026; la pantalla sugiere la más
antigua). Todo pasa en una transacción con la deuda bloqueada, para que dos abonos al mismo
tiempo no dejen el saldo negativo ni se pisen.
"""

from collections.abc import Iterable

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.modelos import Abono, Deuda, User
from backend.reglas.cartera import deuda_saldada, saldo_tras_abono, validar_abono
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
        saldo_anterior=saldo_anterior,
        saldo=deuda.saldo,
        saldada=saldada,
    )


def al_saldar_deuda(session: Session, deuda: Deuda) -> None:
    """Punto de enganche para HU16 (Cerrar deuda, de Alejandro): HU14 lo llama dentro de la
    transacción del abono cuando el saldo de la deuda llega a $0 (E3).

    HU16 lo llena con RN08: cerrar la deuda (`estado = 'cerrada'`, `cerrada_en`), marcar su
    pedido como Cerrado y sacar al cliente de la lista de deudores si ya no debe nada. No hace
    commit: lo hace `registrar_abono`. Hasta entonces la deuda queda abierta con saldo $0.
    """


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
