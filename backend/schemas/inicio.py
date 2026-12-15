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
    id: int
    cliente: ClienteResumen
    pedido_id: int
    saldo: int
    creada_en: datetime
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
