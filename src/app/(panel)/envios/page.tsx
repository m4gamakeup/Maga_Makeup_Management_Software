import type { Metadata } from "next";

import { EnviosWhatsApp } from "@/components/envios/envios-whatsapp";

export const metadata: Metadata = { title: "Envíos WhatsApp · Maga Make Up" };

export default function EnviosPage() {
  return <EnviosWhatsApp />;
}
