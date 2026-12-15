"""Inicio por rol: junta pedidos, inventario y cartera en una sola consulta para el panel.

Solo lee. Las reglas de qué cuenta como pendiente viven en `backend.reglas.inicio`.
"""

from collections import defaultdict
from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.modelos import Cliente, Compra, Deuda, Pedido, Producto
from backend.reglas.cartera import saldo_cliente
from backend.reglas.inicio import (
    ESTADOS_TERMINADOS,
    LIMITE_LISTA_INICIO,
    compra_por_recibir,
    contado_sin_pagar,
    cuota_inicial_por_fijar,
    deuda_antigua,
    dias_desde,
    esperando_cuota_inicial,
    necesita_compra,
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
    por_cliente: dict[object, list[Deuda]] = defaultdict(list)
    for deuda in deudas:
        if deuda.saldo > 0:
            por_cliente[deuda.cliente_id].append(deuda)
    mayor_saldo = sorted(
        (
            ClienteConSaldo(
                cliente=_cliente(lista[0].cliente),
                saldo=saldo_cliente(d.saldo for d in lista),
                deudas=len(lista),
            )
            for lista in por_cliente.values()
        ),
        key=lambda c: (-c.saldo, c.cliente.nombre),
    )
    antiguas = [d for d in deudas if d.saldo > 0 and deuda_antigua(d.creada_en, ahora)]

    return Inicio(
        cartera_por_cobrar=saldo_cliente(d.saldo for d in deudas),
        clientes_con_saldo=len(por_cliente),
        pedidos_en_curso=len(pedidos),
        productos_agotados=len(agotados),
        cuota_inicial_por_fijar=sum(cuota_inicial_por_fijar(p.estado) for p in pedidos),
        esperando_cuota_inicial=sum(esperando_cuota_inicial(p.estado) for p in pedidos),
        contado_sin_pagar=sum(
            contado_sin_pagar(p.modalidad_pago, p.estado_pago, p.estado) for p in pedidos
        ),
        requieren_compra=sum(necesita_compra(p.requiere_compra, p.estado) for p in pedidos),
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
                dias=dias_desde(d.creada_en, ahora),
            )
            for d in antiguas[:LIMITE_LISTA_INICIO]
        ],
    )
