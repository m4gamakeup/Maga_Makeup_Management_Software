import type { Metadata } from "next";

import { Cartera } from "@/components/cartera/cartera";

export const metadata: Metadata = { title: "Cartera · Maga Make Up" };

export default function CarteraPage() {
  return <Cartera />;
}
