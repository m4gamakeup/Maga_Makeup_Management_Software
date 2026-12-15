"""Salida de GET /api/inicio: lo que necesita el Inicio de cada rol. Dinero en pesos enteros."""

from datetime import datetime

from pydantic import BaseModel

from backend.schemas.pedidos import ClienteResumen


class ProductoAgotado(BaseModel):
    id: int
    nombre: str
    marca: str


class ClienteConSaldo(BaseModel):
    cliente: ClienteResumen
    saldo: int
    deudas: int


class DeudaAntigua(BaseModel):
    """Deuda abierta sin abonar hace más de 30 días. `dias` cuenta desde el último abono o,
    sin abonos, desde la creación (HU14)."""

    id: int
    cliente: ClienteResumen
    pedido_id: int
    saldo: int
    creada_en: datetime
    ultimo_abono_en: datetime | None = None
    dias: int


class PedidoPorEntregar(BaseModel):
    """Un pedido en camino o listo para recoger (HU08), para las listas cortas de la Dueña."""

    id: int
    cliente: ClienteResumen
    estado: str
    fecha_entrega_acordada: datetime | None
    repartidor_nombre: str | None


class Inicio(BaseModel):
    """Indicadores comunes y las listas cortas que cada rol ve primero (docs/diseno.md)."""

    # Indicadores, iguales para los tres roles.
    cartera_por_cobrar: int
    clientes_con_saldo: int
    pedidos_en_curso: int
    productos_agotados: int
    # Dueña: pedidos que esperan algo de ella.
    cuota_inicial_por_fijar: int
    esperando_cuota_inicial: int
    contado_sin_pagar: int
    requieren_compra: int
    # HU05: pedidos autorizados con productos que no tienen proveedor (compra a mano en HU07).
    autorizados_sin_proveedor: int = 0
    # HU07: compras al proveedor que aún no llegan a la bodega.
    compras_por_recibir: int
    agotados: list[ProductoAgotado]
    # Dueña: despacho y entrega (HU08).
    listos_para_despachar: int
    en_camino: list[PedidoPorEntregar]
    listos_para_recoger: list[PedidoPorEntregar]
    # Contador: cartera.
    mayor_saldo: list[ClienteConSaldo]
    deudas_antiguas: int
    deudas_antiguas_lista: list[DeudaAntigua]
    # Contador: abonos de la quincena en curso (HU14).
    abonos_quincena: int
    abonos_quincena_cantidad: int
    quincena_desde: datetime
    # Contador: deudas que llegaron a $0 y se cerraron solas en la quincena en curso (HU16).
    deudas_cerradas_quincena: int = 0
    # Contador: envío del estado de cuenta de la quincena por WhatsApp (HU12).
    envio_quincenal_pendiente: bool = False
    clientes_por_enviar: int = 0
    # Administrador: envíos de WhatsApp fallidos en los últimos 15 días (HU12).
    envios_fallidos: int = 0
