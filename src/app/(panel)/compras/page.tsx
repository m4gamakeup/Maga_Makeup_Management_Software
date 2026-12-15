import type { Metadata } from "next";

import { ListaCompras } from "@/components/compras/lista-compras";

export const metadata: Metadata = { title: "Compras · Maga Make Up" };

export default function ComprasPage() {
  return <ListaCompras />;
}
