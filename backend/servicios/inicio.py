"""Inicio por rol: junta pedidos, inventario y cartera en una sola consulta para el panel.

Solo lee. Las reglas de qué cuenta como pendiente viven en `backend.reglas.inicio`.
"""

from datetime import UTC, datetime

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from backend.modelos import Abono, Cliente, Compra, Deuda, Pedido, Producto
from backend.reglas.cartera import ESTADO_DEUDA_CERRADA, saldo_cliente
from backend.reglas.inicio import (
    ESTADOS_TERMINADOS,
    LIMITE_LISTA_INICIO,
    compra_por_recibir,
    contado_sin_pagar,
    cuota_inicial_por_fijar,
    deuda_antigua,
    dias_desde,
    esperando_cuota_inicial,
    inicio_de_quincena,
    necesita_compra,
    ultimo_movimiento,
)
from backend.reglas.inventario import esta_agotado
from backend.schemas.inicio import (
    ClienteConSaldo,
    DeudaAntigua,
    Inicio,
    PedidoPorEntregar,
    ProductoAgotado,
)
from backend.schemas.pedidos import ClienteResumen
from backend.servicios import envios as servicio_envios
from backend.servicios.autorizacion import avisos_sin_proveedor
from backend.servicios.cartera import lista_deudores
from backend.servicios.despacho import pedido_listo_para_despachar

ESTADO_ABIERTA = "abierta"


def _cliente(cliente: Cliente) -> ClienteResumen:
    return ClienteResumen(id=cliente.id, nombre=cliente.nombre, telefono=cliente.telefono)


def _por_entregar(pedidos: list[Pedido], estado: str) -> list[PedidoPorEntregar]:
    """Pedidos en ese estado, el de entrega acordada más próxima primero (HU08)."""
    lejos = datetime.max.replace(tzinfo=UTC)
    seleccion = sorted(
        (p for p in pedidos if p.estado == estado),
        key=lambda p: (_utc(p.fecha_entrega_acordada) if p.fecha_entrega_acordada else lejos, p.id),
    )
    return [
        PedidoPorEntregar(
            id=p.id,
            cliente=_cliente(p.cliente),
            estado=p.estado,
            fecha_entrega_acordada=p.fecha_entrega_acordada,
            repartidor_nombre=p.repartidor_nombre,
        )
        for p in seleccion[:LIMITE_LISTA_INICIO]
    ]


def _utc(fecha: datetime) -> datetime:
    return fecha if fecha.tzinfo else fecha.replace(tzinfo=UTC)


def resumen(session: Session, ahora: datetime | None = None) -> Inicio:
    ahora = ahora or datetime.now(UTC)

    pedidos = list(
        session.scalars(select(Pedido).where(Pedido.estado.not_in(ESTADOS_TERMINADOS))).unique()
    )

    agotados = [
        p
        for p in session.scalars(
            select(Producto).where(Producto.activo.is_(True)).order_by(Producto.nombre)
        )
        if esta_agotado(p.existencia)
    ]

    estados_compras = list(session.scalars(select(Compra.estado)))

    deudas = list(
        session.scalars(
            select(Deuda).where(Deuda.estado == ESTADO_ABIERTA).order_by(Deuda.creada_en)
        ).unique()
    )
    # La misma lista de deudores de Cartera (HU13): ya viene con el mayor saldo primero.
    mayor_saldo = [
        ClienteConSaldo(cliente=d.cliente, saldo=d.saldo, deudas=d.deudas)
        for d in lista_deudores(session)
    ]
    ultimo_abono = dict(
        session.execute(
            select(Abono.deuda_id, func.max(Abono.registrado_en))
            .where(Abono.deuda_id.in_([d.id for d in deudas]))
            .group_by(Abono.deuda_id)
        ).all()
    )
    antiguas = [
        d
        for d in deudas
        if d.saldo > 0 and deuda_antigua(d.creada_en, ahora, ultimo_abono.get(d.id))
    ]
    desde = inicio_de_quincena(ahora)
    abonado, cantidad_abonos = session.execute(
        select(func.coalesce(func.sum(Abono.valor), 0), func.count(Abono.id)).where(
            Abono.registrado_en >= desde.astimezone(UTC)
        )
    ).one()
    cerradas_quincena = session.scalar(
        select(func.count(Deuda.id)).where(
            Deuda.estado == ESTADO_DEUDA_CERRADA,
            Deuda.cerrada_en >= desde.astimezone(UTC),
        )
    )

    return Inicio(
        cartera_por_cobrar=saldo_cliente(d.saldo for d in deudas),
        clientes_con_saldo=len(mayor_saldo),
        pedidos_en_curso=len(pedidos),
        productos_agotados=len(agotados),
        cuota_inicial_por_fijar=sum(cuota_inicial_por_fijar(p.estado) for p in pedidos),
        esperando_cuota_inicial=sum(esperando_cuota_inicial(p.estado) for p in pedidos),
        contado_sin_pagar=sum(
            contado_sin_pagar(p.modalidad_pago, p.estado_pago, p.estado) for p in pedidos
        ),
        requieren_compra=sum(necesita_compra(p.requiere_compra, p.estado) for p in pedidos),
        autorizados_sin_proveedor=len(avisos_sin_proveedor(session, pedidos)),
        listos_para_despachar=sum(pedido_listo_para_despachar(p) for p in pedidos),
        en_camino=_por_entregar(pedidos, "despachado"),
        listos_para_recoger=_por_entregar(pedidos, "listo_para_recoger"),
        compras_por_recibir=sum(compra_por_recibir(estado) for estado in estados_compras),
        agotados=[
            ProductoAgotado(id=p.id, nombre=p.nombre, marca=p.marca)
            for p in agotados[:LIMITE_LISTA_INICIO]
        ],
        mayor_saldo=mayor_saldo[:LIMITE_LISTA_INICIO],
        deudas_antiguas=len(antiguas),
        deudas_antiguas_lista=[
            DeudaAntigua(
                id=d.id,
                cliente=_cliente(d.cliente),
                pedido_id=d.pedido_id,
                saldo=d.saldo,
                creada_en=d.creada_en,
                ultimo_abono_en=ultimo_abono.get(d.id),
                dias=dias_desde(ultimo_movimiento(d.creada_en, ultimo_abono.get(d.id)), ahora),
            )
            for d in antiguas[:LIMITE_LISTA_INICIO]
        ],
        abonos_quincena=int(abonado),
        abonos_quincena_cantidad=int(cantidad_abonos),
        quincena_desde=desde,
        deudas_cerradas_quincena=int(cerradas_quincena or 0),
        envio_quincenal_pendiente=servicio_envios.quincena_pendiente(session, ahora),
        clientes_por_enviar=servicio_envios.clientes_por_enviar(session, ahora),
        envios_fallidos=servicio_envios.envios_fallidos(session, ahora),
    )
