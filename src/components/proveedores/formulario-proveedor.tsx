"use client";

import { useEffect, useMemo, useState, type FormEvent } from "react";
import { LoaderCircle, Plus, Search, Trash2 } from "lucide-react";

import {
  api,
  ApiError,
  type Id,
  type Producto,
  type ProveedorDetalle,
  type ProveedorNuevo,
} from "@/lib/api";
import { formatearTelefono } from "@/lib/formato";
import { cn } from "@/lib/utils";

import {
  Campo,
  CampoMonto,
  claseBoton,
  claseCampo,
  claseCampoError,
  Nota,
  propsError,
} from "../formulario";

type Fila = { producto_id: Id; nombre: string; detalle: string; precio_compra: number | null };

type Errores = Partial<Record<string, string>>;

// Los mensajes que cuentan son los de la API; estos solo evitan una llamada.
const MENSAJES = {
  nombre: "Escribe el nombre del proveedor.",
  telefono: "Escribe el teléfono del proveedor.",
  precio: "Escribe a qué precio se compró.",
  red: "No pudimos guardar el proveedor. Revisa tu conexión e inténtalo de nuevo.",
};

const MAX_SUGERENCIAS = 8;

/** Quita tildes y mayúsculas para buscar "rimel" y encontrar "Rímel". */
function normalizar(texto: string): string {
  return texto.normalize("NFD").replace(/\p{Diacritic}/gu, "").toLowerCase();
}

function describir(p: { marca: string; peso: string | null }): string {
  return [p.marca, p.peso].filter(Boolean).join(" · ");
}

/**
 * Registrar un proveedor con nombre, teléfono y, si se quiere, los productos que ofrece con su
 * precio de compra (HU06, E1 a E3). Con `proveedor`, corrige sus datos con las mismas reglas.
 */
export function FormularioProveedor({
  proveedor,
  onGuardado,
  onCancelar,
  onAbrirExistente,
}: {
  proveedor?: ProveedorDetalle;
  onGuardado: (proveedor: ProveedorDetalle) => void;
  onCancelar: () => void;
  onAbrirExistente: (id: Id) => void;
}) {
  const [nombre, setNombre] = useState(proveedor?.nombre ?? "");
  const [telefono, setTelefono] = useState(
    proveedor ? formatearTelefono(proveedor.telefono) : "",
  );
  const [filas, setFilas] = useState<Fila[]>(
    () =>
      proveedor?.productos.map((p) => ({
        producto_id: p.producto_id,
        nombre: p.nombre,
        detalle: describir(p),
        precio_compra: p.precio_compra,
      })) ?? [],
  );
  const [catalogo, setCatalogo] = useState<Producto[] | null>(null);
  const [errorCatalogo, setErrorCatalogo] = useState(false);
  const [busqueda, setBusqueda] = useState("");
  const [errores, setErrores] = useState<Errores>({});
  const [existente, setExistente] = useState<Id | null>(null);
  const [guardando, setGuardando] = useState(false);

  useEffect(() => {
    const control = new AbortController();
    api
      .inventario("", { signal: control.signal, cache: "no-store" })
      .then(setCatalogo)
      .catch(() => {
        if (!control.signal.aborted) setErrorCatalogo(true);
      });
    return () => control.abort();
  }, []);

  const sugerencias = useMemo(() => {
    const texto = normalizar(busqueda.trim());
    if (!catalogo || !texto) return [];
    const elegidos = new Set(filas.map((f) => f.producto_id));
    return catalogo
      .filter(
        (p) =>
          !elegidos.has(p.id) &&
          normalizar(`${p.nombre} ${p.marca} ${p.peso ?? ""}`).includes(texto),
      )
      .slice(0, MAX_SUGERENCIAS);
  }, [busqueda, catalogo, filas]);

  function agregar(producto: Producto) {
    setFilas((actuales) => [
      ...actuales,
      {
        producto_id: producto.id,
        nombre: producto.nombre,
        detalle: describir(producto),
        precio_compra: null,
      },
    ]);
    setBusqueda("");
    setErrores((e) => ({ ...e, productos: undefined }));
  }

  function quitar(id: Id) {
    setFilas((actuales) => actuales.filter((f) => f.producto_id !== id));
    setErrores((e) => ({ ...e, productos: undefined }));
  }

  async function guardar(evento: FormEvent<HTMLFormElement>) {
    evento.preventDefault();
    const nuevos: Errores = {};
    if (!nombre.trim()) nuevos.nombre = MENSAJES.nombre;
    if (!telefono.trim()) nuevos.telefono = MENSAJES.telefono;
    filas.forEach((f, i) => {
      if (!f.precio_compra) nuevos[`productos.${i}.precio_compra`] = MENSAJES.precio;
    });
    setErrores(nuevos);
    setExistente(null);
    if (Object.keys(nuevos).length > 0) return;

    const datos: ProveedorNuevo = {
      nombre,
      telefono,
      productos: filas.map((f) => ({ producto_id: f.producto_id, precio_compra: f.precio_compra })),
    };
    setGuardando(true);
    try {
      onGuardado(
        await (proveedor
          ? api.editarProveedor(proveedor.id, datos)
          : api.registrarProveedor(datos)),
      );
    } catch (error) {
      if (error instanceof ApiError && error.status === 422) {
        const { nombre: n, telefono: t, productos } = error.fields;
        setErrores({ nombre: n, telefono: t, productos, ...error.paths });
      } else if (error instanceof ApiError && error.status === 409) {
        setErrores({ telefono: error.message });
        setExistente(error.existenteId);
      } else setErrores({ form: MENSAJES.red });
      setGuardando(false);
    }
  }

  return (
    <form noValidate onSubmit={guardar} className="space-y-4">
      {errores.form && <Nota tono="error">{errores.form}</Nota>}

      <Campo id="proveedor-nombre" etiqueta="Nombre" obligatorio error={errores.nombre}>
        <input
          {...propsError("proveedor-nombre", errores.nombre)}
          autoComplete="off"
          value={nombre}
          onChange={(e) => setNombre(e.target.value)}
          className={cn(claseCampo, errores.nombre && claseCampoError)}
        />
      </Campo>

      <Campo
        id="proveedor-telefono"
        etiqueta="Teléfono"
        obligatorio
        error={errores.telefono}
        ayuda="Celular de 10 dígitos o fijo de Medellín (604 y 7 dígitos). No se puede repetir."
      >
        <input
          {...propsError("proveedor-telefono", errores.telefono)}
          type="tel"
          inputMode="tel"
          value={telefono}
          onChange={(e) => {
            setTelefono(e.target.value);
            setExistente(null);
          }}
          className={cn(claseCampo, "tabular-nums", errores.telefono && claseCampoError)}
        />
      </Campo>
      {existente && existente !== proveedor?.id && (
        <div className="space-y-2 rounded-lg bg-estado-advertencia px-3 py-2.5 text-[13px] text-estado-advertencia-foreground">
          <p className="text-pretty">
            No se guardó para no duplicarlo. Ábrelo si quieres revisar o corregir sus datos.
          </p>
          <button
            type="button"
            onClick={() => onAbrirExistente(existente)}
            className={claseBoton.secundario}
          >
            Abrir proveedor
          </button>
        </div>
      )}

      <fieldset aria-describedby={errores.productos ? "productos-error" : undefined}>
        <legend className="text-[12.5px] font-medium">
          Productos que ofrece <span className="font-normal text-muted-foreground">(opcional)</span>
        </legend>
        <p className="mt-0.5 text-[12.5px] text-muted-foreground">
          Elige productos de Inventario y escribe a qué precio se los compras. Si el producto aún no
          existe, regístralo primero en Inventario.
        </p>

        {filas.length > 0 && (
          <ul className="mt-3 space-y-3">
            {filas.map((f, i) => {
              const idPrecio = `precio-${f.producto_id}`;
              const errorPrecio = errores[`productos.${i}.precio_compra`];
              return (
                <li
                  key={f.producto_id}
                  className="grid grid-cols-[1fr_auto] items-end gap-x-2 gap-y-2 rounded-lg border border-border-soft p-3 sm:grid-cols-[1fr_9rem_auto]"
                >
                  <div className="min-w-0 self-center">
                    <p className="break-words text-sm font-medium">{f.nombre}</p>
                    {f.detalle && (
                      <p className="break-words text-xs text-muted-foreground">{f.detalle}</p>
                    )}
                  </div>
                  <button
                    type="button"
                    onClick={() => quitar(f.producto_id)}
                    aria-label={`Quitar ${f.nombre}`}
                    className={cn(claseBoton.fantasma, "sm:order-last")}
                  >
                    <Trash2 className="size-[18px]" strokeWidth={1.5} aria-hidden="true" />
                  </button>
                  <div className="col-span-2 sm:col-span-1">
                    <Campo id={idPrecio} etiqueta="Precio de compra" error={errorPrecio}>
                      <CampoMonto
                        id={idPrecio}
                        valor={f.precio_compra}
                        onCambio={(v) => {
                          setFilas((actuales) =>
                            actuales.map((x) =>
                              x.producto_id === f.producto_id ? { ...x, precio_compra: v } : x,
                            ),
                          );
                          setErrores((e) => ({ ...e, [`productos.${i}.precio_compra`]: undefined }));
                        }}
                        error={errorPrecio}
                      />
                    </Campo>
                  </div>
                </li>
              );
            })}
          </ul>
        )}

        {errores.productos && (
          <p id="productos-error" className="mt-2 text-[12.5px] text-estado-error-foreground">
            {errores.productos}
          </p>
        )}

        <div className="relative mt-3">
          <label htmlFor="proveedor-buscar-producto" className="sr-only">
            Buscar producto para agregar
          </label>
          <span className="pointer-events-none absolute left-3 top-1/2 -translate-y-1/2 text-muted-foreground">
            <Search className="size-[18px]" strokeWidth={1.5} aria-hidden="true" />
          </span>
          <input
            id="proveedor-buscar-producto"
            type="search"
            autoComplete="off"
            placeholder={catalogo === null && !errorCatalogo ? "Cargando productos…" : "Agregar producto: nombre o marca"}
            disabled={catalogo === null}
            value={busqueda}
            onChange={(e) => setBusqueda(e.target.value)}
            className={cn(claseCampo, "pl-10")}
          />
        </div>
        {errorCatalogo && (
          <p className="mt-2 text-[12.5px] text-estado-error-foreground">
            No pudimos cargar los productos. Puedes guardar el proveedor y agregarlos después.
          </p>
        )}
        {busqueda.trim() && catalogo && (
          <ul className="mt-2 divide-y divide-border-soft rounded-lg border border-border-soft">
            {sugerencias.length === 0 && (
              <li className="px-3 py-3 text-sm text-muted-foreground">
                Ningún producto coincide o ya está en la lista.
              </li>
            )}
            {sugerencias.map((p) => (
              <li key={p.id}>
                <button
                  type="button"
                  onClick={() => agregar(p)}
                  className="flex w-full items-center gap-3 px-3 py-2.5 text-left text-sm transition-colors duration-150 hover:bg-fila-hover"
                >
                  <Plus className="size-4 shrink-0 text-primary" strokeWidth={2} aria-hidden="true" />
                  <span className="min-w-0">
                    <span className="block break-words font-medium">{p.nombre}</span>
                    <span className="block break-words text-xs text-muted-foreground">
                      {describir(p)}
                      {!p.activo && " · Inactivo"}
                    </span>
                  </span>
                </button>
              </li>
            ))}
          </ul>
        )}
      </fieldset>

      <div className="flex flex-col-reverse gap-2 pt-2 sm:flex-row sm:justify-end">
        <button type="button" onClick={onCancelar} className={claseBoton.secundario}>
          Cancelar
        </button>
        <button type="submit" disabled={guardando} className={claseBoton.principal}>
          {guardando && (
            <LoaderCircle className="size-[18px] animate-spin" strokeWidth={2} aria-hidden="true" />
          )}
          {guardando ? "Guardando…" : proveedor ? "Guardar cambios" : "Guardar proveedor"}
        </button>
      </div>
    </form>
  );
}
