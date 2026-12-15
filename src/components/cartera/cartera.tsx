"use client";

import { useEffect, useState } from "react";

import { cn } from "@/lib/utils";

import { BuscarCliente } from "./buscar-cliente";
import { ListaDeudas } from "./lista-deudas";
import { ListaDeudores } from "./lista-deudores";

type Vista = "deudores" | "deudas";

const VISTAS: { valor: Vista; texto: string; titulo: string }[] = [
  { valor: "deudores", texto: "Deudores", titulo: "Lista de deudores" },
  { valor: "deudas", texto: "Deudas abiertas", titulo: "Deudas abiertas" },
];

/** `/cartera?vista=deudas` abre la pestaña de deudas; cualquier otra cosa, la de deudores. */
function vistaDeLaUrl(): Vista {
  return new URLSearchParams(window.location.search).get("vista") === "deudas"
    ? "deudas"
    : "deudores";
}

/**
 * Sección Cartera: la lista de deudores (HU13, abre por defecto) y las deudas abiertas (HU10),
 * en dos pestañas. El buscador de arriba abre el estado de cuenta de cualquier cliente (HU11).
 */
export function Cartera() {
  const [vista, setVista] = useState<Vista>("deudores");

  useEffect(() => {
    // eslint-disable-next-line react-hooks/set-state-in-effect -- pestaña que llega en la URL
    setVista(vistaDeLaUrl());
  }, []);

  function cambiar(nueva: Vista) {
    setVista(nueva);
    const url = new URL(window.location.href);
    if (nueva === "deudas") url.searchParams.set("vista", "deudas");
    else url.searchParams.delete("vista");
    window.history.replaceState(null, "", url);
  }

  const titulo = VISTAS.find((v) => v.valor === vista)?.titulo;

  return (
    <>
      <div>
        <p className="text-xs font-medium uppercase tracking-wide text-muted-foreground">
          Cartera
        </p>
        <h1 className="mt-2 text-balance font-serif text-[30px] font-semibold leading-tight">
          {titulo}
        </h1>
      </div>

      <div
        role="tablist"
        aria-label="Qué ver en Cartera"
        className="mt-5 grid w-full grid-cols-2 gap-1 rounded-lg bg-muted p-1 sm:inline-grid sm:w-auto"
      >
        {VISTAS.map((opcion) => (
          <button
            key={opcion.valor}
            type="button"
            role="tab"
            id={`pestana-${opcion.valor}`}
            aria-selected={vista === opcion.valor}
            aria-controls={`panel-${opcion.valor}`}
            onClick={() => cambiar(opcion.valor)}
            className={cn(
              "h-10 rounded-md px-2 text-[13px] font-medium leading-tight transition-colors sm:px-4 sm:text-sm duration-150 focus-visible:outline focus-visible:outline-2 focus-visible:outline-ring",
              vista === opcion.valor
                ? "bg-card text-foreground shadow-card"
                : "text-muted-foreground hover:text-foreground",
            )}
          >
            {opcion.texto}
          </button>
        ))}
      </div>

      <BuscarCliente />

      <div role="tabpanel" id={`panel-${vista}`} aria-labelledby={`pestana-${vista}`}>
        {vista === "deudores" ? <ListaDeudores /> : <ListaDeudas />}
      </div>
    </>
  );
}
