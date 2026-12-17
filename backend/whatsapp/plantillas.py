"""Plantillas de WhatsApp del sistema (ADR 0002, HU12): una sola fuente para enviarlas, para
mostrarlas en Configuración y para crearlas en Meta
(`backend/scripts/create_whatsapp_templates.py`).

Todas son de categoría UTILIDAD: cortas, sobre la cuenta del cliente y sin promociones. El PDF del
estado de cuenta va en el encabezado (documento); el texto lleva variables {{1}}, {{2}}...
"""

from dataclasses import dataclass
from typing import Any

IDIOMA = "es"
CATEGORIA = "UTILITY"
PIE = "Maga Make Up · Cuidado personal"

ESTADO_CUENTA_QUINCENAL = "estado_cuenta_quincenal"
ESTADO_CUENTA_ACTUALIZADO = "estado_cuenta_actualizado"


@dataclass(frozen=True)
class Variable:
    numero: int
    dato: str  # qué dato del sistema va en {{n}}
    ejemplo: str  # ejemplo que exige Meta para aprobarla


@dataclass(frozen=True)
class Plantilla:
    nombre: str
    cuando: str
    cuerpo: str
    variables: tuple[Variable, ...]
    encabezado_documento: bool = True
    pie: str = PIE


PLANTILLAS: tuple[Plantilla, ...] = (
    Plantilla(
        nombre=ESTADO_CUENTA_QUINCENAL,
        cuando="Envío de la quincena a todos los clientes con saldo.",
        cuerpo=(
            "Hola {{1}}, te compartimos tu estado de cuenta de Maga Make Up con corte al {{2}}. "
            "Tu saldo pendiente es de {{3}}. En el documento adjunto ves tus compras y abonos. "
            "Si tienes alguna duda, responde a este mensaje."
        ),
        variables=(
            Variable(1, "Nombre del cliente", "Laura"),
            Variable(2, "Fecha de corte", "15 de diciembre de 2026"),
            Variable(3, "Saldo pendiente", "$85.000"),
        ),
    ),
    Plantilla(
        nombre=ESTADO_CUENTA_ACTUALIZADO,
        cuando="Envío a un solo cliente, cuando el Contador lo elige.",
        cuerpo=(
            "Hola {{1}}, te enviamos tu estado de cuenta actualizado de Maga Make Up. "
            "Hoy tu saldo pendiente es de {{2}}. En el documento adjunto ves tus compras y "
            "abonos. Si tienes alguna duda, responde a este mensaje."
        ),
        variables=(
            Variable(1, "Nombre del cliente", "Laura"),
            Variable(2, "Saldo pendiente", "$85.000"),
        ),
    ),
)


def pesos(valor: int) -> str:
    """$85.000: sin espacio, para que WhatsApp no parta el valor en dos líneas."""
    return f"${valor:,}".replace(",", ".")


def plantilla(nombre: str) -> Plantilla:
    return next(p for p in PLANTILLAS if p.nombre == nombre)


def texto_con_valores(p: Plantilla, valores: list[str]) -> str:
    """El cuerpo con sus variables reemplazadas, para la vista previa y las pruebas."""
    texto = p.cuerpo
    for numero, valor in enumerate(valores, start=1):
        texto = texto.replace(f"{{{{{numero}}}}}", valor)
    return texto


def mensaje(nombre: str, valores: list[str], nombre_pdf: str) -> dict[str, Any]:
    """El objeto `template` para POST /{phone_number_id}/messages. El id del PDF subido lo pone
    `cliente.py` en el encabezado."""
    p = plantilla(nombre)
    if len(valores) != len(p.variables):
        raise ValueError(f"La plantilla {nombre} lleva {len(p.variables)} variables.")
    componentes: list[dict[str, Any]] = []
    if p.encabezado_documento:
        componentes.append(
            {
                "type": "header",
                "parameters": [{"type": "document", "document": {"filename": nombre_pdf}}],
            }
        )
    componentes.append(
        {"type": "body", "parameters": [{"type": "text", "text": v} for v in valores]}
    )
    return {"name": p.nombre, "language": {"code": IDIOMA}, "components": componentes}


def texto_libre(mensaje_meta: dict[str, Any]) -> str:
    """El mismo mensaje como texto normal, para proveedores sin plantillas (UltraMsg): el cuerpo
    con sus variables reemplazadas y el pie debajo. Sale del objeto que arma `mensaje()`, así el
    texto es idéntico en los dos proveedores."""
    p = plantilla(mensaje_meta["name"])
    valores = [
        str(parametro.get("text", ""))
        for componente in mensaje_meta.get("components", [])
        if componente.get("type") == "body"
        for parametro in componente.get("parameters", [])
    ]
    texto = texto_con_valores(p, valores)
    return f"{texto}\n\n{p.pie}" if p.pie else texto


def definicion_para_meta(p: Plantilla, header_handle: str | None) -> dict[str, Any]:
    """Cuerpo de POST /{waba_id}/message_templates para crear la plantilla en Meta.
    `header_handle` es el ejemplo del PDF subido con la Resumable Upload API."""
    componentes: list[dict[str, Any]] = []
    if p.encabezado_documento:
        encabezado: dict[str, Any] = {"type": "HEADER", "format": "DOCUMENT"}
        if header_handle:
            encabezado["example"] = {"header_handle": [header_handle]}
        componentes.append(encabezado)
    componentes.append(
        {
            "type": "BODY",
            "text": p.cuerpo,
            "example": {"body_text": [[v.ejemplo for v in p.variables]]},
        }
    )
    if p.pie:
        componentes.append({"type": "FOOTER", "text": p.pie})
    return {"name": p.nombre, "language": IDIOMA, "category": CATEGORIA, "components": componentes}
