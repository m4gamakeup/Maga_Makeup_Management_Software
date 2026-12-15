"use client";

import { useCallback, useEffect, useState } from "react";
import { CircleAlert, Package, Pencil, RotateCw } from "lucide-react";

import { api, type Id, type ProveedorDetalle } from "@/lib/api";
import { formatearPesos, formatearTelefono } from "@/lib/formato";

import { claseBoton } from "../formulario";
import { PanelLateral } from "../panel-lateral";
import { FormularioProveedor } from "./formulario-proveedor";

type Vista = "detalle" | "editar";

type Carga =
  | { tipo: "cargando" }
  | { tipo: "listo"; proveedor: ProveedorDetalle }
  | { tipo: "error" };

/**
 * Panel de un proveedor (HU06): su teléfono, los productos que ofrece con su precio de compra y
 * "Editar" para corregir sus datos o sus productos.
 */
export function PanelProveedor({
  proveedorId,
  nombre,
  onCerrar,
  onEditado,
  onAbrir,
}: {
  proveedorId: Id | null;
  /** Nombre de la lista, para el título mientras carga el detalle. */
  nombre: string;
  onCerrar: () => void;
  onEditado: (proveedor: ProveedorDetalle) => void;
  onAbrir: (id: Id) => void;
}) {
  const [vista, setVista] = useState<Vista>("detalle");
  const [carga, setCarga] = useState<Carga>({ tipo: "cargando" });

  const cargar = useCallback(async (id: Id, signal?: AbortSignal) => {
    setCarga({ tipo: "cargando" });
    try {
      setCarga({ tipo: "listo", proveedor: await api.proveedor(id, { signal, cache: "no-store" }) });
    } catch {
      if (!signal?.aborted) setCarga({ tipo: "error" });
    }
  }, []);

  useEffect(() => {
    if (!proveedorId) return;
    const control = new AbortController();
    // eslint-disable-next-line react-hooks/set-state-in-effect -- carga desde la API al abrir
    setVista("detalle");
    void cargar(proveedorId, control.signal);
    return () => control.abort();
  }, [proveedorId, cargar]);

  const proveedor = carga.tipo === "listo" ? carga.proveedor : null;
  const pie =
    proveedor && vista === "detalle" ? (
      <div className="flex justify-end">
        <button type="button" onClick={() => setVista("editar")} className={claseBoton.principal}>
          <Pencil className="size-[18px]" strokeWidth={1.5} aria-hidden="true" />
          Editar proveedor
        </button>
      </div>
    ) : undefined;

  return (
    <PanelLateral
      abierto={proveedorId !== null}
      onCerrar={onCerrar}
      sobretitulo="Proveedores"
      titulo={vista === "editar" ? "Editar proveedor" : (proveedor?.nombre ?? nombre)}
      pie={pie}
    >
      {carga.tipo === "cargando" && (
        <div className="space-y-3" aria-label="Cargando proveedor">
          {Array.from({ length: 4 }, (_, i) => (
            <div key={i} className="h-12 animate-pulse rounded-lg bg-muted" />
          ))}
        </div>
      )}

      {carga.tipo === "error" && proveedorId && (
        <div role="alert" className="flex flex-wrap items-center justify-between gap-3">
          <p className="flex items-center gap-2 text-sm">
            <CircleAlert
              className="size-5 text-estado-error-foreground"
              strokeWidth={1.5}
              aria-hidden="true"
            />
            No pudimos cargar el proveedor.
          </p>
          <button
            type="button"
            onClick={() => void cargar(proveedorId)}
            className={claseBoton.secundario}
          >
            <RotateCw className="size-[18px]" strokeWidth={1.5} aria-hidden="true" />
            Reintentar
          </button>
        </div>
      )}

      {proveedor && vista === "editar" && (
        <FormularioProveedor
          key={proveedor.id}
          proveedor={proveedor}
          onGuardado={(editado) => {
            setCarga({ tipo: "listo", proveedor: editado });
            setVista("detalle");
            onEditado(editado);
          }}
          onCancelar={() => setVista("detalle")}
          onAbrirExistente={onAbrir}
        />
      )}

      {proveedor && vista === "detalle" && (
        <div className="space-y-7">
          <dl className="text-sm">
            <dt className="text-xs text-muted-foreground">Teléfono</dt>
            <dd className="mt-0.5 whitespace-nowrap tabular-nums">
              {formatearTelefono(proveedor.telefono)}
            </dd>
          </dl>

          <section aria-labelledby="titulo-productos" className="space-y-3">
            <h3 id="titulo-productos" className="text-sm font-semibold">
              Productos que ofrece
              {proveedor.productos.length > 0 && (
                <span className="ml-1.5 font-normal tabular-nums text-muted-foreground">
                  {proveedor.productos.length}
                </span>
              )}
            </h3>

            {proveedor.productos.length === 0 ? (
              <div className="flex flex-col items-center rounded-lg border border-dashed border-border px-4 py-8 text-center">
                <Package
                  className="size-7 text-muted-foreground"
                  strokeWidth={1.5}
                  aria-hidden="true"
                />
                <p className="mt-2 text-sm">Aún no tiene productos.</p>
                <p className="mt-1 text-pretty text-xs text-muted-foreground">
                  Agrégaselos con <span className="font-medium">Editar proveedor</span>.
                </p>
              </div>
            ) : (
              <ul className="divide-y divide-border-soft rounded-lg border border-border-soft">
                {proveedor.productos.map((p) => (
                  <li
                    key={p.producto_id}
                    className="flex items-start justify-between gap-3 px-3 py-2.5 text-sm"
                  >
                    <div className="min-w-0">
                      <p className="break-words font-medium">{p.nombre}</p>
                      <p className="break-words text-xs text-muted-foreground">
                        {[p.marca, p.peso].filter(Boolean).join(" · ")}
                        {!p.activo && " · Inactivo"}
                      </p>
                    </div>
                    <span className="shrink-0 whitespace-nowrap font-medium tabular-nums">
                      {formatearPesos(p.precio_compra)}
                    </span>
                  </li>
                ))}
              </ul>
            )}
          </section>
        </div>
      )}
    </PanelLateral>
  );
}
