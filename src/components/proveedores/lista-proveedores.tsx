"use client";

import { useCallback, useEffect, useState } from "react";
import { ChevronRight, CircleAlert, Plus, RotateCw, Search, Store, X } from "lucide-react";

import { api, type Id, type ProveedorDetalle, type ProveedorEnLista } from "@/lib/api";
import { formatearTelefono } from "@/lib/formato";
import { cn } from "@/lib/utils";

import { claseBoton, claseCampo, Toast } from "../formulario";
import { PanelLateral } from "../panel-lateral";
import { FormularioProveedor } from "./formulario-proveedor";
import { PanelProveedor } from "./panel-proveedor";

type Carga =
  | { tipo: "cargando" }
  | { tipo: "listo"; proveedores: ProveedorEnLista[] }
  | { tipo: "error" };

/** Quita tildes y mayúsculas para buscar "cosmeticos" y encontrar "Cosméticos". */
function normalizar(texto: string): string {
  return texto.normalize("NFD").replace(/\p{Diacritic}/gu, "").toLowerCase();
}

function coincide(proveedor: ProveedorEnLista, texto: string): boolean {
  const buscado = normalizar(texto.trim());
  if (!buscado) return true;
  const digitos = buscado.replace(/\D/g, "");
  if (digitos && digitos.length === buscado.replace(/\s/g, "").length)
    return proveedor.telefono.includes(digitos);
  return normalizar(proveedor.nombre).includes(buscado);
}

function productos(n: number): string {
  if (n === 0) return "Sin productos";
  return n === 1 ? "1 producto" : `${n} productos`;
}

/** Toast de E1: dice qué se guardó, no solo "Guardado" (docs/diseno.md, Avisos). */
function avisoRegistrado(p: ProveedorDetalle): string {
  const n = p.productos.length;
  if (n === 0) return `${p.nombre} quedó registrado.`;
  return `${p.nombre} quedó registrado con ${n === 1 ? "1 producto" : `${n} productos`}.`;
}

/**
 * Sección Proveedores (HU06): todos los proveedores con su teléfono y cuántos productos ofrecen,
 * un buscador, registrar un proveedor y el panel de cada uno (detalle y editar).
 */
export function ListaProveedores() {
  const [carga, setCarga] = useState<Carga>({ tipo: "cargando" });
  const [texto, setTexto] = useState("");
  const [seleccionado, setSeleccionado] = useState<Id | null>(null);
  const [registrando, setRegistrando] = useState(false);
  const [aviso, setAviso] = useState<string | null>(null);

  const cargar = useCallback(async (signal?: AbortSignal) => {
    setCarga((actual) => (actual.tipo === "listo" ? actual : { tipo: "cargando" }));
    try {
      setCarga({
        tipo: "listo",
        proveedores: await api.listaProveedores({ signal, cache: "no-store" }),
      });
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

  const proveedores = carga.tipo === "listo" ? carga.proveedores : [];
  const visibles = proveedores.filter((p) => coincide(p, texto));
  const nombreAbierto = proveedores.find((p) => p.id === seleccionado)?.nombre ?? "";

  function registrado(proveedor: ProveedorDetalle) {
    setRegistrando(false);
    setAviso(avisoRegistrado(proveedor));
    setTexto("");
    void cargar();
  }

  function editado(proveedor: ProveedorDetalle) {
    setAviso(`Los datos de ${proveedor.nombre} quedaron guardados.`);
    void cargar();
  }

  function abrirExistente(id: Id) {
    setRegistrando(false);
    setSeleccionado(id);
  }

  const botonRegistrar = (
    <button type="button" onClick={() => setRegistrando(true)} className={claseBoton.principal}>
      <Plus className="size-[18px]" strokeWidth={2} aria-hidden="true" />
      Registrar proveedor
    </button>
  );

  return (
    <>
      <div className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <p className="text-xs font-medium uppercase tracking-wide text-muted-foreground">
            Proveedores
          </p>
          <h1 className="mt-2 text-balance font-serif text-[30px] font-semibold leading-tight">
            Proveedores
          </h1>
          {carga.tipo === "listo" && proveedores.length > 0 && (
            <p className="mt-2 text-sm text-muted-foreground">
              <span className="tabular-nums">{proveedores.length}</span>{" "}
              {proveedores.length === 1 ? "proveedor registrado" : "proveedores registrados"}
            </p>
          )}
        </div>
        {botonRegistrar}
      </div>

      <section aria-label="Lista de proveedores" className="mt-8 rounded-xl bg-card shadow-card">
        {carga.tipo === "listo" && proveedores.length > 0 && (
          <div className="border-b border-border-soft p-4">
            <div className="relative w-full md:max-w-xs">
              <label htmlFor="buscar-proveedor" className="sr-only">
                Buscar proveedor por nombre o teléfono
              </label>
              <span className="pointer-events-none absolute left-3 top-1/2 -translate-y-1/2 text-muted-foreground">
                <Search className="size-[18px]" strokeWidth={1.5} aria-hidden="true" />
              </span>
              <input
                id="buscar-proveedor"
                type="search"
                autoComplete="off"
                enterKeyHint="search"
                placeholder="Nombre o teléfono"
                value={texto}
                onChange={(e) => setTexto(e.target.value)}
                className={cn(claseCampo, "pl-10 pr-11 [&::-webkit-search-cancel-button]:hidden")}
              />
              {texto && (
                <button
                  type="button"
                  onClick={() => setTexto("")}
                  aria-label="Borrar búsqueda"
                  className="absolute right-0.5 top-1/2 inline-flex size-10 -translate-y-1/2 items-center justify-center rounded-lg text-muted-foreground transition-colors duration-150 hover:text-foreground"
                >
                  <X className="size-4" strokeWidth={2} aria-hidden="true" />
                </button>
              )}
            </div>
          </div>
        )}

        {carga.tipo === "cargando" && (
          <div className="space-y-3 p-5" aria-label="Cargando proveedores">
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
              No pudimos cargar los proveedores.
            </p>
            <button type="button" onClick={() => void cargar()} className={claseBoton.secundario}>
              <RotateCw className="size-[18px]" strokeWidth={1.5} aria-hidden="true" />
              Reintentar
            </button>
          </div>
        )}

        {carga.tipo === "listo" && proveedores.length === 0 && (
          <div className="flex flex-col items-center px-5 py-14 text-center">
            <Store className="size-8 text-muted-foreground" strokeWidth={1.5} aria-hidden="true" />
            <p className="mt-3 font-serif text-xl font-semibold">Aún no hay proveedores</p>
            <p className="mt-1 max-w-sm text-pretty text-sm text-muted-foreground">
              Regístralos con su teléfono y los productos que te venden para tenerlos a la mano en
              las próximas compras.
            </p>
            <div className="mt-5">{botonRegistrar}</div>
          </div>
        )}

        {carga.tipo === "listo" && proveedores.length > 0 && visibles.length === 0 && (
          <div className="flex flex-col items-center gap-3 px-5 py-10 text-center">
            <p className="text-sm">Ningún proveedor coincide con la búsqueda.</p>
            <button type="button" onClick={() => setTexto("")} className={claseBoton.secundario}>
              Ver todos
            </button>
          </div>
        )}

        {visibles.length > 0 && (
          <ul className="divide-y divide-border-soft md:hidden">
            {visibles.map((p) => (
              <li key={p.id}>
                <button
                  type="button"
                  onClick={() => setSeleccionado(p.id)}
                  className="flex w-full items-start justify-between gap-3 px-4 py-3 text-left text-sm transition-colors duration-150 hover:bg-fila-hover"
                >
                  <div className="min-w-0">
                    <p className="break-words font-medium">{p.nombre}</p>
                    <p className="whitespace-nowrap text-xs tabular-nums text-muted-foreground">
                      {formatearTelefono(p.telefono)}
                    </p>
                  </div>
                  <span
                    className={cn(
                      "shrink-0 whitespace-nowrap text-xs",
                      p.productos === 0 && "text-muted-foreground",
                    )}
                  >
                    {productos(p.productos)}
                  </span>
                </button>
              </li>
            ))}
          </ul>
        )}

        {visibles.length > 0 && (
          <div className="hidden md:block">
            <table className="w-full text-sm">
              <thead>
                <tr className="text-left text-xs text-muted-foreground">
                  <th scope="col" className="px-5 py-3 font-medium">Proveedor</th>
                  <th scope="col" className="px-3 py-3 font-medium">Teléfono</th>
                  <th scope="col" className="px-3 py-3 text-right font-medium">
                    Productos que ofrece
                  </th>
                  <th scope="col" className="w-12 px-3 py-3">
                    <span className="sr-only">Abrir</span>
                  </th>
                </tr>
              </thead>
              <tbody className="divide-y divide-border-soft border-t border-border-soft">
                {visibles.map((p) => (
                  <tr
                    key={p.id}
                    onClick={() => setSeleccionado(p.id)}
                    className="cursor-pointer transition-colors duration-150 hover:bg-fila-hover"
                  >
                    <td className="px-5 py-3">
                      <button
                        type="button"
                        onClick={(e) => {
                          e.stopPropagation();
                          setSeleccionado(p.id);
                        }}
                        className="text-left font-medium text-primary underline-offset-2 hover:underline"
                      >
                        {p.nombre}
                      </button>
                    </td>
                    <td className="whitespace-nowrap px-3 py-3 tabular-nums">
                      {formatearTelefono(p.telefono)}
                    </td>
                    <td
                      className={cn(
                        "px-3 py-3 text-right tabular-nums",
                        p.productos === 0 && "text-muted-foreground",
                      )}
                    >
                      {productos(p.productos)}
                    </td>
                    <td className="px-3 py-3 text-muted-foreground">
                      <ChevronRight className="size-[18px]" strokeWidth={1.5} aria-hidden="true" />
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>

      <PanelProveedor
        proveedorId={seleccionado}
        nombre={nombreAbierto}
        onCerrar={() => setSeleccionado(null)}
        onEditado={editado}
        onAbrir={setSeleccionado}
      />

      <PanelLateral
        abierto={registrando}
        onCerrar={() => setRegistrando(false)}
        sobretitulo="Proveedores"
        titulo="Registrar proveedor"
      >
        <FormularioProveedor
          onGuardado={registrado}
          onCancelar={() => setRegistrando(false)}
          onAbrirExistente={abrirExistente}
        />
      </PanelLateral>

      <Toast mensaje={aviso} onCerrar={() => setAviso(null)} />
    </>
  );
}
