"use client";

import { cn } from "@/lib/utils";

import { claseCampo, claseCampoError, propsError } from "../formulario";

/** Unidades enteras: solo dígitos (las cantidades negativas o con decimales no se pueden escribir;
 * la API las rechaza igual, HU07 E5). Vacío es `null`. */
export function CampoCantidad({
  id,
  valor,
  onCambio,
  error,
  className,
}: {
  id: string;
  valor: number | null;
  onCambio: (valor: number | null) => void;
  error?: string;
  className?: string;
}) {
  return (
    <input
      {...propsError(id, error)}
      inputMode="numeric"
      autoComplete="off"
      value={valor ?? ""}
      onChange={(e) => {
        const digitos = e.target.value.replace(/\D/g, "");
        onCambio(digitos ? Number(digitos) : null);
      }}
      className={cn(claseCampo, "text-right tabular-nums", error && claseCampoError, className)}
    />
  );
}
