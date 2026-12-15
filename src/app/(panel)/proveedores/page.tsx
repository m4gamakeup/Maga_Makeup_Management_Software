import type { Metadata } from "next";

import { ListaProveedores } from "@/components/proveedores/lista-proveedores";

export const metadata: Metadata = { title: "Proveedores · Maga Make Up" };

export default function ProveedoresPage() {
  return <ListaProveedores />;
}
