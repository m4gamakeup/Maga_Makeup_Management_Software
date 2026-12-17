"""Cartera (HU10, HU11, HU13): generar la deuda de un pedido a crédito, consultarla, armar el
estado de cuenta del cliente y la lista de deudores.

Las funciones que escriben (`al_cambiar_estado`, `generar_deuda`, `cargar_envio_a_deuda`) no
hacen commit: las llama el servicio que cambia el estado del pedido (HU04, HU08) dentro de su
propia transacción, para que el cambio de estado y la deuda queden juntos o no quede ninguno.
"""

from collections import defaultdict
from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.modelos import Cliente, Deuda, Pago, Pedido
from backend.reglas.cartera import (
    ESTADO_ENTREGADO,
    ESTADO_PEDIDO_CERRADO,
    MOVIMIENTO_ABONO,
    MOVIMIENTO_COMPRA,
    MOVIMIENTO_COMPRA_CONTADO,
    MOVIMIENTO_CUOTA_INICIAL,
    MOVIMIENTO_PAGO_CONTADO,
    Movimiento,
    cerrar_pedido_al_entregar,
    es_cargo,
    es_deudor,
    genera_deuda,
    movimientos_con_saldo,
    saldo_cliente,
    saldo_inicial,
    situacion_estado_cuenta,
    valor_compra,
)
from backend.reglas.envio import envio_cargado_al_cliente
from backend.reglas.pago import TIPO_CONTADO, valor_pago_contado
from backend.schemas.cartera import (
    AbonoSalida,
    CompraEstadoCuenta,
    DeudaEnLista,
    DeudaSalida,
    DeudasCliente,
    Deudor,
    EstadoCuenta,
    MovimientoEstadoCuenta,
    PedidoEnCurso,
)
from backend.schemas.pedidos import ClienteResumen, LineaSalida
from backend.servicios.errores import NoEncontrado
from backend.servicios.estado_cuenta_pdf import HORA_COLOMBIA

ESTADO_ABIERTA = "abierta"
CLIENTE_NO_EXISTE = "El cliente no existe."
LIMITE_LISTA = 500


def _unidades(pedido: Pedido) -> int:
    return sum(linea.cantidad for linea in pedido.detalle)


def _deuda_del_pedido(session: Session, pedido_id: int) -> Deuda | None:
    return session.scalar(select(Deuda).where(Deuda.pedido_id == pedido_id))


def al_cambiar_estado(session: Session, pedido: Pedido, estado_nuevo: str) -> Deuda | None:
    """Punto único para cambiar el estado de un pedido. HU04 lo llama al registrar la cuota
    inicial completa (`cuota_inicial_abonada`) y HU08 al registrar la entrega (`entregado`).

    Cambia el estado y, si corresponde, genera la deuda. Devuelve la deuda creada o None.

    HU16 E5: si el pedido se entrega cuando su deuda ya está cerrada (crédito desde $100.000
    pagado antes de la entrega), pasa directo a Cerrado (RN08).
    """
    pedido.estado = estado_nuevo
    deuda = (
        generar_deuda(session, pedido)
        if genera_deuda(pedido.modalidad_pago, pedido.total, estado_nuevo)
        else None
    )
    if estado_nuevo == ESTADO_ENTREGADO:
        existente = deuda or _deuda_del_pedido(session, pedido.id)
        if existente is not None and cerrar_pedido_al_entregar(existente.estado):
            pedido.estado = ESTADO_PEDIDO_CERRADO
    # HU05 E2: un crédito desde $100.000 que requiere compra se autoriza al abonar la cuota
    # (después de crear su deuda). Si no corresponde, no hace nada.
    from backend.servicios.autorizacion import autorizar_si_corresponde  # evita ciclo

    autorizar_si_corresponde(session, pedido)
    return deuda


def generar_deuda(session: Session, pedido: Pedido) -> Deuda | None:
    """Crea la deuda del pedido (E1, E2). Una sola por pedido: si ya existe, la devuelve sin
    crear otra. Si el saldo da $0 (cuota igual al total), no crea deuda y devuelve None."""
    existente = _deuda_del_pedido(session, pedido.id)
    if existente is not None:
        return existente

    cuota = pedido.cuota_inicial or 0
    envio = envio_cargado_al_cliente(pedido.costo_envio, _unidades(pedido))
    saldo = saldo_inicial(pedido.total, cuota, envio)
    if saldo <= 0:
        return None

    deuda = Deuda(
        pedido_id=pedido.id,
        cliente_id=pedido.cliente_id,
        valor_total=pedido.total,
        cuota_inicial=cuota,
        costo_envio=envio,
        saldo=saldo,
        estado=ESTADO_ABIERTA,
    )
    session.add(deuda)
    session.flush()
    return deuda


def cargar_envio_a_deuda(session: Session, pedido: Pedido) -> Deuda | None:
    """Para HU08: cuando se fija `pedido.costo_envio` de un pedido cuya deuda ya existe (crédito
    desde $100.000, que nace al pagar la cuota), suma al saldo el envío que le toca al cliente.
    Se puede llamar más de una vez: solo suma la diferencia."""
    deuda = _deuda_del_pedido(session, pedido.id)
    if deuda is None or deuda.estado != ESTADO_ABIERTA:
        return deuda
    nuevo = envio_cargado_al_cliente(pedido.costo_envio, _unidades(pedido))
    deuda.saldo += nuevo - deuda.costo_envio
    deuda.costo_envio = nuevo
    session.flush()
    return deuda


def listar_deudas(session: Session, estado: str | None = None) -> list[Deuda]:
    consulta = select(Deuda).order_by(Deuda.creada_en.desc()).limit(LIMITE_LISTA)
    if estado:
        consulta = consulta.where(Deuda.estado == estado)
    return list(session.scalars(consulta).unique())


def lista_deudores(session: Session) -> list[Deudor]:
    """Lista de deudores (HU13): un cliente por fila con la suma de los saldos de sus deudas
    abiertas, el de mayor saldo primero. Se arma en cada consulta (RN07): el cliente entra cuando
    nace su deuda (E1), aparece una sola vez aunque tenga varias (E2) y sale al quedar en $0."""
    por_cliente: dict[int, list[Deuda]] = defaultdict(list)
    for deuda in session.scalars(select(Deuda).where(Deuda.estado == ESTADO_ABIERTA)).unique():
        if deuda.saldo > 0:
            por_cliente[deuda.cliente_id].append(deuda)
    deudores = []
    for deudas in por_cliente.values():
        saldo = saldo_cliente(d.saldo for d in deudas)
        if not es_deudor(saldo):
            continue
        cliente = deudas[0].cliente
        deudores.append(
            Deudor(
                cliente=_cliente(cliente),
                direccion_trabajo=cliente.direccion_trabajo,
                numero_local=cliente.numero_local,
                saldo=saldo,
                deudas=len(deudas),
            )
        )
    return sorted(deudores, key=lambda d: (-d.saldo, d.cliente.nombre.lower()))


def _cliente_y_deudas(session: Session, cliente_id: int) -> tuple[Cliente, list[Deuda]]:
    """El cliente y todas sus deudas (abiertas y cerradas), la más antigua primero."""
    cliente = session.get(Cliente, cliente_id)
    if cliente is None:
        raise NoEncontrado(CLIENTE_NO_EXISTE)
    deudas = list(
        session.scalars(
            select(Deuda).where(Deuda.cliente_id == cliente_id).order_by(Deuda.creada_en)
        ).unique()
    )
    return cliente, deudas


def _saldo_total(deudas: list[Deuda]) -> int:
    return saldo_cliente(d.saldo for d in deudas if d.estado == ESTADO_ABIERTA)


def deudas_de_cliente(session: Session, cliente_id: int) -> DeudasCliente:
    """Deudas del cliente, la más antigua primero, con su saldo total (E3, E5)."""
    cliente, deudas = _cliente_y_deudas(session, cliente_id)
    return DeudasCliente(
        cliente=_cliente(cliente),
        saldo_total=_saldo_total(deudas),
        deudas=[a_salida(d) for d in deudas],
    )


def estado_de_cuenta(
    session: Session, cliente_id: int, ahora: datetime | None = None
) -> EstadoCuenta:
    """Estado de cuenta del cliente (HU11, HU15, RN07): cada compra a crédito con su valor, la
    cuota inicial, los abonos y su saldo, ordenadas por fecha de compra; todos los movimientos
    ordenados por fecha con el saldo después de cada uno, y el saldo total pendiente. Se arma
    en cada consulta, así que una deuda o un abono nuevos aparecen solos (HU15).

    Cada compra trae sus abonos (HU14), del más antiguo al más reciente.
    """
    from backend.servicios.abonos import abonos_por_deuda  # evita importación circular

    cliente, deudas = _cliente_y_deudas(session, cliente_id)
    abonos = abonos_por_deuda(session, (d.id for d in deudas))
    compras = sorted(
        (_compra(d, abonos[d.id]) for d in deudas), key=lambda c: _en_utc(c.fecha_compra)
    )
    saldo_total = _saldo_total(deudas)
    contado_pagados, en_curso = _pedidos_sin_deuda(
        session, cliente_id, {d.pedido_id for d in deudas}
    )
    return EstadoCuenta(
        cliente=_cliente(cliente),
        fecha_consulta=(ahora or datetime.now(HORA_COLOMBIA)).astimezone(HORA_COLOMBIA),
        situacion=situacion_estado_cuenta(  # type: ignore[arg-type]
            len(deudas), saldo_total, len(contado_pagados) + len(en_curso)
        ),
        saldo_total=saldo_total,
        compras=compras,
        movimientos=_movimientos(compras, {d.id: d for d in deudas}, contado_pagados),
        pedidos_contado=len(contado_pagados)
        + sum(1 for p in en_curso if p.modalidad_pago == "contado"),
        pedidos_en_curso=en_curso,
    )


def _pedidos_sin_deuda(
    session: Session, cliente_id: int, con_deuda: set[int]
) -> tuple[list[tuple[Pedido, Pago]], list[PedidoEnCurso]]:
    """Decisión de Sergio (17 dic 2026): los pedidos del cliente que no generaron deuda. Los de
    contado ya pagados (con su pago) van a los movimientos; el resto (contado sin pagar, crédito
    antes de su deuda) se listan como pedidos en curso, sin sumar al saldo."""
    pedidos = [
        p
        for p in session.scalars(
            select(Pedido).where(Pedido.cliente_id == cliente_id).order_by(Pedido.creado_en)
        ).unique()
        if p.id not in con_deuda
    ]
    pagos = {
        pago.pedido_id: pago
        for pago in session.scalars(
            select(Pago).where(
                Pago.tipo == TIPO_CONTADO, Pago.pedido_id.in_([p.id for p in pedidos] or [0])
            )
        )
    }
    pagados: list[tuple[Pedido, Pago]] = []
    en_curso: list[PedidoEnCurso] = []
    for pedido in pedidos:
        pago = pagos.get(pedido.id)
        if pedido.modalidad_pago == "contado" and pago is not None:
            pagados.append((pedido, pago))
            continue
        en_curso.append(
            PedidoEnCurso(
                pedido_id=pedido.id,
                fecha=pedido.creado_en,
                modalidad_pago=pedido.modalidad_pago,
                estado=pedido.estado,
                estado_pago=pedido.estado_pago,
                valor=valor_pago_contado(pedido.total, pedido.costo_envio, _unidades(pedido)),
                productos=_lineas(pedido),
            )
        )
    return pagados, en_curso


def _movimientos(
    compras: list[CompraEstadoCuenta],
    deudas: dict[int, Deuda],
    contado_pagados: list[tuple[Pedido, Pago]] | None = None,
) -> list[MovimientoEstadoCuenta]:
    """HU15: cada compra (cargo), su cuota inicial y sus abonos, ordenados por fecha con el
    saldo después de cada uno (`movimientos_con_saldo`, RN07).

    La cuota inicial se fecha cuando nació la deuda, que es justo cuando se registró su pago
    (HU04, HU10); nunca antes de la compra.
    """
    todos: list[Movimiento] = []
    for compra in compras:
        fecha_compra = _en_utc(compra.fecha_compra)
        todos.append(
            Movimiento(
                fecha_compra,
                MOVIMIENTO_COMPRA,
                compra.pedido_id,
                compra.deuda_id,
                compra.valor_compra,
            )
        )
        if compra.cuota_inicial:
            fecha_cuota = max(_en_utc(deudas[compra.deuda_id].creada_en), fecha_compra)
            todos.append(
                Movimiento(
                    fecha_cuota,
                    MOVIMIENTO_CUOTA_INICIAL,
                    compra.pedido_id,
                    compra.deuda_id,
                    compra.cuota_inicial,
                )
            )
        for abono in compra.abonos:
            todos.append(
                Movimiento(
                    _en_utc(abono.fecha),
                    MOVIMIENTO_ABONO,
                    compra.pedido_id,
                    compra.deuda_id,
                    abono.valor,
                    medio=abono.medio,
                    id=abono.id,
                )
            )
    # Contado pagado: la compra y su pago por el mismo valor (el saldo no cambia al final). El
    # pago se fecha con lo que registró la Dueña, nunca antes de la compra.
    for pedido, pago in contado_pagados or []:
        fecha_compra = _en_utc(pedido.creado_en)
        todos.append(
            Movimiento(fecha_compra, MOVIMIENTO_COMPRA_CONTADO, pedido.id, None, pago.valor)
        )
        todos.append(
            Movimiento(
                max(_en_utc(pago.fecha), fecha_compra),
                MOVIMIENTO_PAGO_CONTADO,
                pedido.id,
                None,
                pago.valor,
                medio=pago.medio,
                id=pago.id,
            )
        )
    return [
        MovimientoEstadoCuenta(
            fecha=m.fecha,
            tipo=m.tipo,  # type: ignore[arg-type]
            pedido_id=m.pedido_id,
            deuda_id=m.deuda_id,
            cargo=m.valor if es_cargo(m.tipo) else 0,
            abono=0 if es_cargo(m.tipo) else m.valor,
            saldo=saldo,
            medio=m.medio,
        )
        for m, saldo in movimientos_con_saldo(todos)
    ]


def _en_utc(fecha: datetime) -> datetime:
    """Para ordenar: una fecha sin zona horaria (SQLite en las pruebas) se toma como UTC."""
    return fecha if fecha.tzinfo else fecha.replace(tzinfo=UTC)


def _compra(deuda: Deuda, abonos: list[AbonoSalida]) -> CompraEstadoCuenta:
    pedido = deuda.pedido
    return CompraEstadoCuenta(
        deuda_id=deuda.id,
        pedido_id=pedido.id,
        fecha_compra=pedido.creado_en,
        productos=_lineas(pedido),
        valor_total=deuda.valor_total,
        costo_envio=deuda.costo_envio,
        valor_compra=valor_compra(deuda.valor_total, deuda.costo_envio),
        cuota_inicial=deuda.cuota_inicial,
        abonos=abonos,
        saldo=deuda.saldo,
        estado=deuda.estado,  # type: ignore[arg-type]
        cerrada_en=deuda.cerrada_en,
    )


def _cliente(cliente: Cliente) -> ClienteResumen:
    return ClienteResumen(id=cliente.id, nombre=cliente.nombre, telefono=cliente.telefono)


def a_salida(deuda: Deuda) -> DeudaSalida:
    pedido = deuda.pedido
    return DeudaSalida(
        id=deuda.id,
        pedido_id=pedido.id,
        pedido_estado=pedido.estado,
        creada_en=deuda.creada_en,
        valor_total=deuda.valor_total,
        cuota_inicial=deuda.cuota_inicial,
        costo_envio=deuda.costo_envio,
        saldo=deuda.saldo,
        estado=deuda.estado,  # type: ignore[arg-type]
        productos=_lineas(pedido),
    )


def _lineas(pedido: Pedido) -> list[LineaSalida]:
    return [
        LineaSalida(
            producto_id=linea.producto_id,
            nombre=linea.producto.nombre,
            marca=linea.producto.marca,
            peso=linea.producto.peso,
            cantidad=linea.cantidad,
            valor_unitario=linea.valor_unitario,
            subtotal=linea.cantidad * linea.valor_unitario,
        )
        for linea in sorted(pedido.detalle, key=lambda d: d.producto.nombre.lower())
    ]


def a_lista(deuda: Deuda) -> DeudaEnLista:
    return DeudaEnLista(
        id=deuda.id,
        cliente=_cliente(deuda.cliente),
        pedido_id=deuda.pedido_id,
        pedido_estado=deuda.pedido.estado,
        creada_en=deuda.creada_en,
        valor_total=deuda.valor_total,
        saldo=deuda.saldo,
        estado=deuda.estado,  # type: ignore[arg-type]
    )
