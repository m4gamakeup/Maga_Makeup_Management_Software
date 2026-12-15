"""Pago de contado (HU09): la Dueña confirma el pago y el pedido pasa a Pagado.

Un pedido de contado nace Pendiente de pago (E1) y no se da por pagado solo. El pago se registra
una vez, por el valor exacto (total + envío del cliente, RN03), con fecha, medio y comprobante si
es transferencia (E2, E3, RN04). Guardar el pago y marcar el pedido van en la misma transacción.
"""

from datetime import datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.modelos import Pago, Pedido, User
from backend.reglas.pago import (
    PAGO_PAGADO,
    TIPO_CONTADO,
    espera_pago_contado,
    fecha_pago_valida,
    pago_contado_completo,
    requiere_comprobante,
    valor_pago_contado,
)
from backend.schemas.pedidos import PagoContadoNuevo, PagoContadoSalida, PagoSalida
from backend.servicios.cuota_inicial import (
    FALTA_COMPROBANTE,
    FECHA_FUTURA,
    _fecha_del_pago,
    _pedido,
    _pesos,
)
from backend.servicios.errores import Conflicto, ErrorCampo
from backend.servicios.estado_cuenta_pdf import HORA_COLOMBIA
from backend.servicios.pedidos import a_salida

NO_ES_CONTADO = "Este pedido es a crédito: su pago se registra como cuota inicial o abono."
YA_PAGADO = "El pago de este pedido ya se registró."
PAGO_INEXACTO = "El pago de contado debe ser por el valor exacto del pedido ({valor})."


def registrar_pago_contado(
    session: Session,
    pedido_id: int,
    datos: PagoContadoNuevo,
    documento_usuario: str,
    ahora: datetime | None = None,
) -> PagoContadoSalida:
    """HU09 E2, E3: guarda el pago y deja el pedido Pagado."""
    pedido: Pedido = _pedido(session, pedido_id)
    if pedido.modalidad_pago != "contado":
        raise Conflicto("pedido", NO_ES_CONTADO)
    if not espera_pago_contado(pedido.modalidad_pago, pedido.estado_pago):
        raise Conflicto("pedido", YA_PAGADO)

    ahora = (ahora or datetime.now(HORA_COLOMBIA)).astimezone(HORA_COLOMBIA)
    unidades = sum(linea.cantidad for linea in pedido.detalle)
    esperado = valor_pago_contado(pedido.total, pedido.costo_envio, unidades)
    if not pago_contado_completo(datos.valor, esperado):
        raise ErrorCampo("valor", PAGO_INEXACTO.format(valor=_pesos(esperado)))
    if not fecha_pago_valida(datos.fecha, ahora.date()):
        raise ErrorCampo("fecha", FECHA_FUTURA)
    if requiere_comprobante(datos.medio) and not datos.comprobante:
        raise ErrorCampo("comprobante", FALTA_COMPROBANTE)

    pago = Pago(
        pedido_id=pedido.id,
        tipo=TIPO_CONTADO,
        valor=datos.valor,
        fecha=_fecha_del_pago(datos.fecha, ahora),
        medio=datos.medio,
        comprobante=datos.comprobante if requiere_comprobante(datos.medio) else None,
        registrado_por=session.scalar(select(User.id).where(User.document == documento_usuario)),
    )
    session.add(pago)
    pedido.estado_pago = PAGO_PAGADO
    session.commit()
    session.refresh(pedido)
    return PagoContadoSalida(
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
    )
