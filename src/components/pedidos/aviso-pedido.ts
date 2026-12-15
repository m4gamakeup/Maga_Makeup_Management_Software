import type { Pedido } from "@/lib/api";
import { formatearPesos } from "@/lib/formato";

import { nombreEstado } from "../estado-pedido";

/**
 * Aviso al guardar un pedido (HU01, HU03, el inventario de HU02 y la autorización de la compra
 * de HU05).
 */
export function avisoPedidoRegistrado(pedido: Pedido): string {
  const partes = [`Pedido #${pedido.id} registrado por ${formatearPesos(pedido.total)}.`];
  if (pedido.requiere_cuota_inicial && pedido.cuota_inicial !== null)
    partes.push(
      `Cuota inicial de ${formatearPesos(pedido.cuota_inicial)}: queda en «${nombreEstado(pedido.estado)}».`,
    );
  else if (pedido.requiere_cuota_inicial)
    partes.push(`Queda en «${nombreEstado(pedido.estado)}».`);
  if (pedido.estado === "autorizado") {
    // HU05 E1: la compra quedó autorizada y sus compras «Por recibir» ya están en Compras.
    partes.push(pedido.aviso_compra ?? "Compra al proveedor autorizada: ya está en Compras.");
  } else if (pedido.requiere_compra) {
    partes.push(pedido.aviso_compra ?? "Requiere compra al proveedor.");
  } else {
    partes.push("No requiere compra al proveedor.");
  }
  return partes.join(" ");
}
