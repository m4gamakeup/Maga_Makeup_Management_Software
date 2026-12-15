import type { Metadata } from "next";

import { Configuracion } from "@/components/envios/configuracion";

export const metadata: Metadata = { title: "Configuración · Maga Make Up" };

export default function ConfiguracionPage() {
  return <Configuracion />;
}
