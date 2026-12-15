"""Reglas del proveedor (HU06): teléfono único y válido, y los productos que ofrece."""

import re
from collections.abc import Hashable, Sequence

from backend.reglas.cliente import normalizar_telefono

# Celular colombiano (10 dígitos, empieza por 3) o fijo de Medellín y el Valle de Aburrá
# (604 + 7 dígitos). Decisión de boriss, 14 dic 2026.
CELULAR = re.compile(r"^3[0-9]{9}$")
FIJO_MEDELLIN = re.compile(r"^604[0-9]{7}$")

PRODUCTO_REPETIDO = "Ese producto ya está en la lista. Cambia su precio en lugar de repetirlo."


def normalizar_telefono_proveedor(telefono: str) -> str:
    """Igual que el de los clientes: quita espacios, puntos, guiones, paréntesis y el +57."""
    return normalizar_telefono(telefono)


def telefono_proveedor_valido(telefono: str) -> bool:
    """Celular de 10 dígitos que empieza por 3 o fijo de Medellín (604 + 7 dígitos)."""
    return bool(CELULAR.fullmatch(telefono) or FIJO_MEDELLIN.fullmatch(telefono))


def error_en_productos_ofrecidos(productos: Sequence[Hashable]) -> str | None:
    """Los productos que ofrece son opcionales, pero no se repiten. Devuelve el mensaje del
    problema, o None si está bien."""
    if len(set(productos)) != len(productos):
        return PRODUCTO_REPETIDO
    return None


def productos_que_quedarian_sin_precio(
    quitados: Sequence[Hashable], precios_por_producto: dict[Hashable, int]
) -> list[Hashable]:
    """Al quitarle productos a un proveedor, los que se quedarían sin ningún precio de compra.

    `precios_por_producto`: cuántos precios (filas de `producto_proveedores`) tiene hoy cada
    producto. Un producto siempre tiene al menos un precio (sección Inventario), así que no se
    le puede quitar a su único proveedor.
    """
    return [p for p in quitados if precios_por_producto.get(p, 0) <= 1]
