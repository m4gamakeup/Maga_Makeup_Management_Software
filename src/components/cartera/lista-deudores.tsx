"use client";

import { useCallback, useEffect, useState } from "react";
import Link from "next/link";
import { CircleAlert, CircleCheck, RotateCw } from "lucide-react";

import { api, type Deudor } from "@/lib/api";
import { formatearPesos, formatearTelefono } from "@/lib/formato";

import { claseBoton } from "../formulario";

type Carga = { tipo: "cargando" } | { tipo: "listo"; deudores: Deudor[] } | { tipo: "error" };

/** Dónde cobrarle: dirección de trabajo (con el centro comercial) y el local si lo tiene. */
function local(deudor: Deudor): string {
  return deudor.numero_local
    ? `${deudor.direccion_trabajo} · Local ${deudor.numero_local}`
    : deudor.direccion_trabajo;
}

function plural(n: number, uno: string, varios: string): string {
  return `${n} ${n === 1 ? uno : varios}`;
}

/**
 * Lista de deudores (HU13): un cliente por fila con la suma de sus deudas abiertas, el de mayor
 * saldo primero. Nadie la edita: el backend la arma con las deudas abiertas, así el cliente entra
 * solo cuando nace su deuda (E1), aparece una sola vez (E2) y sale al quedar en $0 (HU16).
 */
export function ListaDeudores() {
  const [carga, setCarga] = useState<Carga>({ tipo: "cargando" });

  const cargar = useCallback(async (signal?: AbortSignal) => {
    setCarga({ tipo: "cargando" });
    try {
      setCarga({ tipo: "listo", deudores: await api.deudores({ signal, cache: "no-store" }) });
    } catch {
      if (!signal?.aborted) setCarga({ tipo: "error" });
    }
  }, []);

  useEffect(() => {
    const control = new AbortController();
    // eslint-disable-next-line react-hooks/set-state-in-effect -- carga inicial desde la API
    void cargar(control.signal);
    return () => control.abort();
  }, [cargar]);

  const deudores = carga.tipo === "listo" ? carga.deudores : [];
  const porCobrar = deudores.reduce((suma, deudor) => suma + deudor.saldo, 0);

  return (
    <div className="mt-6 space-y-3">
      {carga.tipo === "listo" && deudores.length > 0 && (
        <p className="text-sm text-muted-foreground">
          <span className="tabular-nums">{deudores.length}</span>{" "}
          {deudores.length === 1 ? "cliente con saldo pendiente" : "clientes con saldo pendiente"}{" "}
          ·{" "}
          <span className="font-medium tabular-nums text-foreground">
            {formatearPesos(porCobrar)}
          </span>{" "}
          por cobrar
        </p>
      )}

      <section aria-label="Lista de deudores" className="rounded-xl bg-card shadow-card">
        {carga.tipo === "cargando" && (
          <div className="space-y-3 p-5" aria-label="Cargando la lista de deudores">
            {Array.from({ length: 4 }, (_, i) => (
              <div key={i} className="h-10 animate-pulse rounded-lg bg-muted" />
            ))}
          </div>
        )}

        {carga.tipo === "error" && (
          <div role="alert" className="flex flex-wrap items-center justify-between gap-3 p-5">
            <p className="flex items-center gap-2 text-sm">
              <CircleAlert
                className="size-5 text-estado-error-foreground"
                strokeWidth={1.5}
                aria-hidden="true"
              />
              No pudimos cargar la lista de deudores.
            </p>
            <button type="button" onClick={() => void cargar()} className={claseBoton.secundario}>
              <RotateCw className="size-[18px]" strokeWidth={1.5} aria-hidden="true" />
              Reintentar
            </button>
          </div>
        )}

        {carga.tipo === "listo" && deudores.length === 0 && (
          <div className="flex flex-col items-center px-5 py-14 text-center">
            <CircleCheck
              className="size-8 text-estado-exito-foreground"
              strokeWidth={1.5}
              aria-hidden="true"
            />
            <p className="mt-3 font-serif text-xl font-semibold">Nadie debe nada por ahora</p>
            <p className="mt-1 max-w-sm text-pretty text-sm text-muted-foreground">
              Cuando se genere una deuda, el cliente entra solo a esta lista con su saldo.
            </p>
          </div>
        )}

        {deudores.length > 0 && (
          <ul className="divide-y divide-border-soft md:hidden">
            {deudores.map((deudor) => (
              <li key={deudor.cliente.id} className="space-y-1.5 px-4 py-3 text-sm">
                <div className="flex items-start justify-between gap-3">
                  <div className="min-w-0">
                    <Link
                      href={`/cartera/clientes/${deudor.cliente.id}`}
                      className="break-words font-medium text-primary underline-offset-2 hover:underline"
                    >
                      {deudor.cliente.nombre}
                    </Link>
                    <p className="text-xs tabular-nums text-muted-foreground">
                      {formatearTelefono(deudor.cliente.telefono)}
                    </p>
                  </div>
                  <div className="shrink-0 text-right">
                    <p className="font-medium tabular-nums">{formatearPesos(deudor.saldo)}</p>
                    <p className="text-xs text-muted-foreground">
                      {plural(deudor.deudas, "deuda", "deudas")}
                    </p>
                  </div>
                </div>
                <p className="break-words text-xs text-muted-foreground">{local(deudor)}</p>
              </li>
            ))}
          </ul>
        )}

        {deudores.length > 0 && (
          <div className="hidden md:block">
            <table className="w-full text-sm">
              <thead>
                <tr className="text-left text-xs text-muted-foreground">
                  <th scope="col" className="px-5 py-3 font-medium">Cliente</th>
                  <th scope="col" className="px-3 py-3 font-medium">Teléfono</th>
                  <th scope="col" className="px-3 py-3 font-medium">Local</th>
                  <th scope="col" className="px-3 py-3 text-right font-medium">Deudas</th>
                  <th scope="col" className="px-5 py-3 text-right font-medium">Saldo pendiente</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-border-soft border-t border-border-soft">
                {deudores.map((deudor) => (
                  <tr
                    key={deudor.cliente.id}
                    className="transition-colors duration-150 hover:bg-fila-hover"
                  >
                    <td className="px-5 py-3">
                      <Link
                        href={`/cartera/clientes/${deudor.cliente.id}`}
                        className="font-medium text-primary underline-offset-2 hover:underline"
                      >
                        {deudor.cliente.nombre}
                      </Link>
                    </td>
                    <td className="whitespace-nowrap px-3 py-3 tabular-nums text-muted-foreground">
                      {formatearTelefono(deudor.cliente.telefono)}
                    </td>
                    <td className="px-3 py-3 text-muted-foreground">{local(deudor)}</td>
                    <td className="px-3 py-3 text-right tabular-nums">{deudor.deudas}</td>
                    <td className="px-5 py-3 text-right font-medium tabular-nums">
                      {formatearPesos(deudor.saldo)}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>
    </div>
  );
}
