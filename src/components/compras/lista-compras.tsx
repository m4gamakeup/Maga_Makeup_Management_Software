"use client";

import { useCallback, useEffect, useState } from "react";
import { CircleAlert, PackageCheck, Plus, RotateCw, Truck } from "lucide-react";

import { api, type Compra, type EstadoCompra } from "@/lib/api";
import { formatearFechaCorta, formatearFechaHora, formatearPesos } from "@/lib/formato";
import { cn } from "@/lib/utils";

import { Chip } from "../chip";
import { BadgeCompra } from "../estado-pedido";
import { claseBoton, Toast } from "../formulario";
import { PanelCompra } from "./panel-compra";
import { RegistrarCompra } from "./registrar-compra";

type Carga = { tipo: "cargando" } | { tipo: "listo"; compras: Compra[] } | { tipo: "error" };
type Filtro = "todas" | EstadoCompra;
type Abierta = { compra: Compra; vista: "detalle" | "llegada" } | null;

const FILTROS: { valor: Filtro; texto: string }[] = [
  { valor: "todas", texto: "Todas" },
  { valor: "por_recibir", texto: "Por recibir" },
  { valor: "recibida_con_novedades", texto: "Con novedades" },
  { valor: "recibida", texto: "Completas" },
];

const SIN_VISIBLES: Record<EstadoCompra, string> = {
  por_recibir: "No hay compras por recibir.",
  recibida_con_novedades: "Ninguna compra llegó con faltantes o rechazos.",
  recibida: "Aún no hay compras que hayan llegado completas.",
};

const plural = (n: number, uno: string, varios: string) => (n === 1 ? uno : varios);

function productos(compra: Compra): string {
  return compra.lineas.map((l) => l.nombre).join(", ");
}

/** "faltaron 3 · 2 rechazadas", solo si la compra ya llegó y hubo novedades. */
function novedades(compra: Compra): string | null {
  const partes: string[] = [];
  const faltan = compra.unidades_faltantes ?? 0;
  const rechazadas = compra.unidades_rechazadas ?? 0;
  if (faltan > 0) partes.push(`${plural(faltan, "faltó", "faltaron")} ${faltan}`);
  if (rechazadas > 0) partes.push(`${rechazadas} ${plural(rechazadas, "rechazada", "rechazadas")}`);
  return partes.length > 0 ? partes.join(" · ") : null;
}

/**
 * Sección Compras (HU07): las compras al proveedor con su estado. Registrar una compra la deja
 * por recibir; al registrar su llegada, las unidades que pasan la revisión de calidad suben al
 * inventario y lo que faltó o se rechazó queda en la compra.
 */
export function ListaCompras() {
  const [filtro, setFiltro] = useState<Filtro>("todas");
  const [carga, setCarga] = useState<Carga>({ tipo: "cargando" });
  const [registrar, setRegistrar] = useState(false);
  const [abierta, setAbierta] = useState<Abierta>(null);
  const [aviso, setAviso] = useState<string | null>(null);
  const cerrarAviso = useCallback(() => setAviso(null), []);

  const cargar = useCallback(async (signal?: AbortSignal) => {
    setCarga((actual) => (actual.tipo === "listo" ? actual : { tipo: "cargando" }));
    try {
      setCarga({ tipo: "listo", compras: await api.compras({ signal, cache: "no-store" }) });
    } catch {
      if (!signal?.aborted) setCarga({ tipo: "error" });
    }
  }, []);

  // El Inicio abre `/compras?filtro=por_recibir`.
  useEffect(() => {
    const pedido = new URLSearchParams(window.location.search).get("filtro");
    if (FILTROS.some((f) => f.valor === pedido))
      // eslint-disable-next-line react-hooks/set-state-in-effect -- filtro que llega desde el Inicio
      setFiltro(pedido as Filtro);
  }, []);

  useEffect(() => {
    const control = new AbortController();
    // eslint-disable-next-line react-hooks/set-state-in-effect -- carga desde la API
    void cargar(control.signal);
    return () => control.abort();
  }, [cargar]);

  const compras = carga.tipo === "listo" ? carga.compras : [];
  const conteo = (valor: Filtro) =>
    valor === "todas" ? compras.length : compras.filter((c) => c.estado === valor).length;
  const visibles = filtro === "todas" ? compras : compras.filter((c) => c.estado === filtro);
  const porRecibir = conteo("por_recibir");

  function registrada(compra: Compra) {
    setRegistrar(false);
    setAviso(`Compra #${compra.id} registrada a ${compra.proveedor.nombre}: queda por recibir.`);
    void cargar();
  }

  function llegada(compra: Compra) {
    setAbierta(null);
    const suben = compra.unidades_aprobadas ?? 0;
    const extra = novedades(compra);
    setAviso(
      `Llegada registrada: ${plural(suben, "subió", "subieron")} ${suben} ${plural(suben, "unidad", "unidades")} al inventario.` +
        (extra ? ` En la compra ${extra}.` : ""),
    );
    void cargar();
  }

  const botonRegistrar = (
    <button type="button" onClick={() => setRegistrar(true)} className={claseBoton.principal}>
      <Plus className="size-[18px]" strokeWidth={2} aria-hidden="true" />
      Registrar compra
    </button>
  );

  return (
    <>
      <div className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <p className="text-xs font-medium uppercase tracking-wide text-muted-foreground">
            Compras
          </p>
          <h1 className="mt-2 text-balance font-serif text-[30px] font-semibold leading-tight">
            Compras al proveedor
          </h1>
          {carga.tipo === "listo" && compras.length > 0 && (
            <p className="mt-2 text-sm text-muted-foreground">
              <span className="tabular-nums">{porRecibir}</span> por recibir
            </p>
          )}
        </div>
        {botonRegistrar}
      </div>

      <section aria-label="Compras al proveedor" className="mt-8 rounded-xl bg-card shadow-card">
        {carga.tipo === "listo" && compras.length > 0 && (
          <div
            className="flex flex-wrap gap-2 border-b border-border-soft p-4"
            role="group"
            aria-label="Filtrar compras"
          >
            {FILTROS.map(({ valor, texto }) => (
              <Chip key={valor} activo={filtro === valor} onClick={() => setFiltro(valor)}>
                {texto} <span className="tabular-nums">{conteo(valor)}</span>
              </Chip>
            ))}
          </div>
        )}

        {carga.tipo === "cargando" && (
          <div className="space-y-3 p-5" aria-label="Cargando compras">
            {Array.from({ length: 4 }, (_, i) => (
              <div key={i} className="h-12 animate-pulse rounded-lg bg-muted" />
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
              No pudimos cargar las compras.
            </p>
            <button type="button" onClick={() => void cargar()} className={claseBoton.secundario}>
              <RotateCw className="size-[18px]" strokeWidth={1.5} aria-hidden="true" />
              Reintentar
            </button>
          </div>
        )}

        {carga.tipo === "listo" && compras.length === 0 && (
          <div className="flex flex-col items-center px-5 py-14 text-center">
            <Truck className="size-8 text-muted-foreground" strokeWidth={1.5} aria-hidden="true" />
            <p className="mt-3 font-serif text-xl font-semibold">Aún no hay compras</p>
            <p className="mt-1 max-w-sm text-pretty text-sm text-muted-foreground">
              Registra lo que le compras al proveedor. Cuando llegue a la bodega, registras su
              llegada y el inventario se actualiza.
            </p>
            <div className="mt-5">{botonRegistrar}</div>
          </div>
        )}

        {carga.tipo === "listo" && compras.length > 0 && visibles.length === 0 && (
          <div className="flex flex-col items-center gap-3 px-5 py-10 text-center">
            <p className="text-sm">{filtro !== "todas" && SIN_VISIBLES[filtro]}</p>
            <button
              type="button"
              onClick={() => setFiltro("todas")}
              className={claseBoton.secundario}
            >
              Ver todas
            </button>
          </div>
        )}

        {visibles.length > 0 && (
          <ul className="divide-y divide-border-soft md:hidden">
            {visibles.map((compra) => {
              const extra = novedades(compra);
              return (
                <li key={compra.id}>
                  <button
                    type="button"
                    onClick={() => setAbierta({ compra, vista: "detalle" })}
                    className="flex w-full flex-col gap-1.5 px-4 py-3 text-left text-sm transition-colors duration-150 hover:bg-fila-hover"
                  >
                    <span className="flex w-full flex-wrap items-start justify-between gap-2">
                      <span className="font-medium tabular-nums">Compra #{compra.id}</span>
                      <BadgeCompra estado={compra.estado} />
                    </span>
                    <span className="break-words">{compra.proveedor.nombre}</span>
                    <span className="break-words text-xs text-muted-foreground">
                      {productos(compra)}
                    </span>
                    <span className="flex w-full flex-wrap justify-between gap-x-3 text-xs text-muted-foreground">
                      <span>
                        <span className="tabular-nums">{compra.unidades_compradas}</span>{" "}
                        {plural(compra.unidades_compradas, "unidad", "unidades")} ·{" "}
                        {formatearFechaCorta(compra.creada_en)}
                      </span>
                      <span className="whitespace-nowrap font-medium tabular-nums text-foreground">
                        {formatearPesos(compra.total)}
                      </span>
                    </span>
                    {extra && (
                      <span className="text-xs text-estado-advertencia-foreground">{extra}</span>
                    )}
                  </button>
                </li>
              );
            })}
          </ul>
        )}

        {visibles.length > 0 && (
          <div className="hidden md:block">
            <table className="w-full text-sm">
              <thead>
                <tr className="text-left text-xs text-muted-foreground">
                  <th scope="col" className="px-5 py-3 font-medium">Compra</th>
                  <th scope="col" className="px-3 py-3 font-medium">Proveedor</th>
                  <th scope="col" className="px-3 py-3 font-medium">Productos</th>
                  <th scope="col" className="px-3 py-3 text-right font-medium">Unidades</th>
                  <th scope="col" className="px-3 py-3 text-right font-medium">Valor</th>
                  <th scope="col" className="px-3 py-3 font-medium">Estado</th>
                  <th scope="col" className="px-3 py-3">
                    <span className="sr-only">Acciones</span>
                  </th>
                </tr>
              </thead>
              <tbody className="divide-y divide-border-soft border-t border-border-soft">
                {visibles.map((compra) => {
                  const extra = novedades(compra);
                  return (
                    <tr
                      key={compra.id}
                      onClick={() => setAbierta({ compra, vista: "detalle" })}
                      className="cursor-pointer transition-colors duration-150 hover:bg-fila-hover"
                    >
                      <td className="px-5 py-3 align-top">
                        <button
                          type="button"
                          onClick={(e) => {
                            e.stopPropagation();
                            setAbierta({ compra, vista: "detalle" });
                          }}
                          className="font-medium tabular-nums underline-offset-2 hover:underline"
                        >
                          #{compra.id}
                        </button>
                        <p
                          className="text-xs text-muted-foreground"
                          title={formatearFechaHora(compra.creada_en)}
                        >
                          {formatearFechaCorta(compra.creada_en)}
                        </p>
                      </td>
                      <td className="px-3 py-3 align-top">{compra.proveedor.nombre}</td>
                      <td className="max-w-72 px-3 py-3 align-top">
                        <p className="break-words">{productos(compra)}</p>
                        {extra && (
                          <p className="text-xs text-estado-advertencia-foreground">{extra}</p>
                        )}
                      </td>
                      <td className="px-3 py-3 text-right align-top tabular-nums">
                        {compra.unidades_compradas}
                      </td>
                      <td className="whitespace-nowrap px-3 py-3 text-right align-top tabular-nums">
                        {formatearPesos(compra.total)}
                      </td>
                      <td className="px-3 py-3 align-top">
                        <BadgeCompra estado={compra.estado} />
                      </td>
                      <td className="px-3 py-2 text-right align-top">
                        {compra.estado === "por_recibir" && (
                          <button
                            type="button"
                            onClick={(e) => {
                              e.stopPropagation();
                              setAbierta({ compra, vista: "llegada" });
                            }}
                            className={cn(claseBoton.secundario, "h-9 whitespace-nowrap")}
                          >
                            <PackageCheck className="size-4" strokeWidth={1.5} aria-hidden="true" />
                            Registrar llegada
                          </button>
                        )}
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        )}
      </section>

      <RegistrarCompra
        abierto={registrar}
        onCerrar={() => setRegistrar(false)}
        onGuardada={registrada}
      />
      {abierta && (
        <PanelCompra
          key={`${abierta.compra.id}-${abierta.vista}`}
          compra={abierta.compra}
          vistaInicial={abierta.vista}
          onCerrar={() => setAbierta(null)}
          onLlegada={llegada}
        />
      )}
      <Toast mensaje={aviso} onCerrar={cerrarAviso} />
    </>
  );
}
