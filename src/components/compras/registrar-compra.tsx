"use client";

import { useEffect, useState, type FormEvent } from "react";
import { LoaderCircle, Minus, PackagePlus, Plus, Trash2 } from "lucide-react";

import { api, ApiError, type Compra, type Id, type Producto, type Proveedor } from "@/lib/api";
import { formatearPesos } from "@/lib/formato";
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
import { PanelLateral } from "../panel-lateral";
import { FormularioProducto } from "../productos/formulario-producto";
import { ImagenProducto } from "../productos/imagen-producto";
import { CampoCantidad } from "./campo-cantidad";

type Linea = { producto: Producto; cantidad: number | null; precio: number | null };
type Errores = Record<string, string | undefined>;
type Vista = "compra" | "producto";

/** Mismos textos que la API (backend/schemas/compras.py); la API decide. */
const MENSAJES = {
  proveedor_id: "Elige el proveedor.",
  lineas: "Agrega al menos un producto a la compra.",
  cantidad: "La cantidad comprada debe ser mayor a 0.",
  precio: "El precio de compra debe ser mayor a $0.",
  proveedores: "No pudimos cargar los proveedores. Cierra el panel y vuelve a intentarlo.",
  sinProveedores:
    "Aún no hay proveedores registrados. Cuando haya alguno, podrás registrarle compras.",
  red: "No pudimos registrar la compra. Revisa tu conexión e inténtalo de nuevo.",
};

/** Precio sugerido: el que ya tiene el producto con ese proveedor; si no, el de referencia. */
function precioSugerido(producto: Producto, proveedorId: Id): number {
  return (
    producto.proveedores.find((p) => p.proveedor_id === proveedorId)?.precio_compra ??
    producto.precio_compra
  );
}

/**
 * Panel "Registrar compra" (HU07): el proveedor y los productos que se le compraron, con cantidad
 * y precio. Queda por recibir; la existencia cambia cuando se registra su llegada. Un producto que
 * aún no existe se registra aquí mismo con los datos de HU01 (E2).
 */
export function RegistrarCompra({
  abierto,
  onCerrar,
  onGuardada,
}: {
  abierto: boolean;
  onCerrar: () => void;
  onGuardada: (compra: Compra) => void;
}) {
  const [vista, setVista] = useState<Vista>("compra");
  const [proveedores, setProveedores] = useState<Proveedor[] | null>(null);
  const [errorProveedores, setErrorProveedores] = useState(false);
  const [proveedorId, setProveedorId] = useState<Id | null>(null);
  const [lineas, setLineas] = useState<Linea[]>([]);
  const [textoProducto, setTextoProducto] = useState("");
  const [resultados, setResultados] = useState<Producto[] | null>(null);
  const [errores, setErrores] = useState<Errores>({});
  const [guardando, setGuardando] = useState(false);

  const proveedor = proveedores?.find((p) => p.id === proveedorId) ?? null;
  // Sin texto no hay resultados (los de la búsqueda anterior se quedan mientras llega la nueva).
  const encontrados = textoProducto.trim() ? resultados : null;

  useEffect(() => {
    if (!abierto) return;
    const control = new AbortController();
    api
      .proveedores({ signal: control.signal, cache: "no-store" })
      .then((lista) => {
        setProveedores(lista);
        setErrorProveedores(false);
      })
      .catch(() => {
        if (!control.signal.aborted) setErrorProveedores(true);
      });
    return () => control.abort();
  }, [abierto]);

  // Buscar productos mientras se escribe (espera 250 ms entre teclas).
  useEffect(() => {
    const texto = textoProducto.trim();
    if (!texto) return;
    const control = new AbortController();
    const temporizador = setTimeout(() => {
      api
        .buscarProductos(texto, { signal: control.signal })
        .then(setResultados)
        .catch(() => {
          if (!control.signal.aborted) setResultados([]);
        });
    }, 250);
    return () => {
      clearTimeout(temporizador);
      control.abort();
    };
  }, [textoProducto]);

  function reiniciar() {
    setVista("compra");
    setProveedorId(null);
    setLineas([]);
    setTextoProducto("");
    setResultados(null);
    setErrores({});
    setGuardando(false);
  }

  function cerrar() {
    reiniciar();
    onCerrar();
  }

  function agregarProducto(producto: Producto) {
    if (proveedorId === null) return;
    setLineas((actuales) => {
      if (actuales.some((l) => l.producto.id === producto.id)) return actuales;
      return [
        ...actuales,
        { producto, cantidad: 1, precio: precioSugerido(producto, proveedorId) },
      ];
    });
    setTextoProducto("");
    setResultados(null);
    setErrores((e) => ({ ...e, lineas: undefined }));
    setVista("compra");
  }

  function cambiarLinea(indice: number, cambio: Partial<Linea>) {
    setLineas((actuales) => actuales.map((l, i) => (i === indice ? { ...l, ...cambio } : l)));
    setErrores((e) => ({
      ...e,
      [`lineas.${indice}.cantidad_comprada`]: undefined,
      [`lineas.${indice}.precio_compra`]: undefined,
    }));
  }

  function quitar(indice: number) {
    setLineas((actuales) => actuales.filter((_, i) => i !== indice));
    // Los errores por línea se refieren a posiciones: al quitar una, ya no aplican.
    setErrores((e) => ({ form: e.form, proveedor_id: e.proveedor_id }));
  }

  async function guardar(evento?: FormEvent) {
    evento?.preventDefault();
    const nuevos: Errores = {};
    if (proveedorId === null) nuevos.proveedor_id = MENSAJES.proveedor_id;
    if (lineas.length === 0) nuevos.lineas = MENSAJES.lineas;
    lineas.forEach((l, i) => {
      if (!l.cantidad) nuevos[`lineas.${i}.cantidad_comprada`] = MENSAJES.cantidad;
      if (!l.precio) nuevos[`lineas.${i}.precio_compra`] = MENSAJES.precio;
    });
    setErrores(nuevos);
    if (Object.keys(nuevos).length > 0) return;

    setGuardando(true);
    try {
      const compra = await api.registrarCompra({
        proveedor_id: proveedorId,
        lineas: lineas.map((l) => ({
          producto_id: l.producto.id,
          cantidad_comprada: l.cantidad,
          precio_compra: l.precio,
        })),
      });
      reiniciar();
      onGuardada(compra);
    } catch (error) {
      if (error instanceof ApiError && error.status === 422) setErrores(error.paths);
      else setErrores({ form: MENSAJES.red });
      setGuardando(false);
    }
  }

  // Total provisional con lo que tiene la pantalla; el de la compra lo calcula la API.
  const total = lineas.reduce((suma, l) => suma + (l.cantidad ?? 0) * (l.precio ?? 0), 0);
  const unidades = lineas.reduce((suma, l) => suma + (l.cantidad ?? 0), 0);

  const pie =
    vista === "compra" ? (
      <div className="flex items-center justify-between gap-4">
        <div className="min-w-0" aria-live="polite">
          <p className="text-xs text-muted-foreground">
            Total de la compra
            {unidades > 0 && (
              <>
                {" · "}
                <span className="tabular-nums">{unidades}</span>{" "}
                {unidades === 1 ? "unidad" : "unidades"}
              </>
            )}
          </p>
          <p className="font-serif text-2xl font-semibold tabular-nums">{formatearPesos(total)}</p>
        </div>
        <button
          type="submit"
          form="form-registrar-compra"
          disabled={guardando}
          className={cn(claseBoton.principal, "h-11")}
        >
          {guardando && (
            <LoaderCircle className="size-[18px] animate-spin" strokeWidth={2} aria-hidden="true" />
          )}
          {guardando ? "Guardando…" : "Registrar compra"}
        </button>
      </div>
    ) : undefined;

  return (
    <PanelLateral
      abierto={abierto}
      onCerrar={cerrar}
      sobretitulo="Compras"
      titulo={vista === "producto" ? "Registrar producto" : "Registrar compra"}
      pie={pie}
    >
      {vista === "producto" && proveedor && (
        <FormularioProducto
          nombreInicial={textoProducto}
          compra={{ proveedor, precioCompra: null }}
          onGuardado={agregarProducto}
          onCancelar={() => setVista("compra")}
          textoCancelar="Volver a la compra"
        />
      )}

      {vista === "compra" && (
        <form id="form-registrar-compra" noValidate onSubmit={guardar} className="space-y-7">
          {errores.form && <Nota tono="error">{errores.form}</Nota>}

          {/* 1. Proveedor */}
          <section aria-labelledby="titulo-proveedor" className="space-y-3">
            <h3 id="titulo-proveedor" className="text-sm font-semibold">
              Proveedor
            </h3>
            {errorProveedores && <Nota tono="error">{MENSAJES.proveedores}</Nota>}
            {proveedores?.length === 0 && <Nota tono="advertencia">{MENSAJES.sinProveedores}</Nota>}
            <Campo
              id="compra-proveedor"
              etiqueta="¿A quién se le compró?"
              obligatorio
              error={errores.proveedor_id}
            >
              <select
                {...propsError("compra-proveedor", errores.proveedor_id)}
                value={proveedorId ?? ""}
                disabled={!proveedores || proveedores.length === 0}
                onChange={(e) => {
                  setProveedorId(e.target.value ? Number(e.target.value) : null);
                  setErrores((x) => ({ ...x, proveedor_id: undefined }));
                }}
                className={cn(claseCampo, errores.proveedor_id && claseCampoError)}
              >
                <option value="">{proveedores ? "Elige el proveedor" : "Cargando…"}</option>
                {proveedores?.map((p) => (
                  <option key={p.id} value={p.id}>
                    {p.nombre}
                  </option>
                ))}
              </select>
            </Campo>
          </section>

          {/* 2. Productos */}
          <section aria-labelledby="titulo-productos-compra" className="space-y-3">
            <h3 id="titulo-productos-compra" className="text-sm font-semibold">
              Productos
            </h3>
            <div>
              <Campo
                id="compra-producto"
                etiqueta="Buscar por nombre, marca o peso"
                error={errores.lineas}
                ayuda={proveedorId === null ? "Elige primero el proveedor." : undefined}
              >
                <input
                  {...propsError("compra-producto", errores.lineas)}
                  type="search"
                  autoComplete="off"
                  placeholder="Labial, base, Marca A…"
                  disabled={proveedorId === null}
                  value={textoProducto}
                  onChange={(e) => setTextoProducto(e.target.value)}
                  className={cn(claseCampo, errores.lineas && claseCampoError)}
                />
              </Campo>
              {encontrados && proveedorId !== null && (
                <div className="mt-2 overflow-hidden rounded-lg border border-border bg-card">
                  {encontrados.length === 0 ? (
                    <p className="px-3 py-3 text-sm text-muted-foreground">
                      No hay productos con ese nombre.
                    </p>
                  ) : (
                    <ul className="max-h-64 divide-y divide-border-soft overflow-y-auto">
                      {encontrados.map((producto) => {
                        const yaEsta = lineas.some((l) => l.producto.id === producto.id);
                        return (
                          <li key={producto.id}>
                            <button
                              type="button"
                              disabled={yaEsta}
                              onClick={() => agregarProducto(producto)}
                              className="flex w-full items-center gap-3 px-3 py-2 text-left transition-colors duration-150 hover:bg-fila-hover disabled:opacity-60"
                            >
                              <ImagenProducto src={producto.imagen_url} nombre={producto.nombre} />
                              <span className="min-w-0 flex-1">
                                <span className="block break-words text-sm font-medium">
                                  {producto.nombre}
                                </span>
                                <span className="block break-words text-xs text-muted-foreground">
                                  {[producto.marca, producto.peso].filter(Boolean).join(" · ")} ·{" "}
                                  {yaEsta ? "ya está en la compra" : `${producto.existencia} en inventario`}
                                </span>
                              </span>
                              <span className="shrink-0 text-sm tabular-nums">
                                {formatearPesos(precioSugerido(producto, proveedorId))}
                              </span>
                            </button>
                          </li>
                        );
                      })}
                    </ul>
                  )}
                  <button
                    type="button"
                    onClick={() => setVista("producto")}
                    className="flex w-full items-center gap-2 border-t border-border-soft px-3 py-2.5 text-sm font-medium text-primary transition-colors duration-150 hover:bg-fila-hover"
                  >
                    <PackagePlus className="size-[18px]" strokeWidth={1.5} aria-hidden="true" />
                    Registrar producto nuevo
                  </button>
                </div>
              )}
            </div>

            {lineas.length > 0 && (
              <ul className="divide-y divide-border-soft rounded-lg border border-border">
                {lineas.map((linea, indice) => {
                  const ruta = `lineas.${indice}`;
                  const errorProducto = errores[`${ruta}.producto_id`];
                  const errorCantidad = errores[`${ruta}.cantidad_comprada`];
                  const errorPrecio = errores[`${ruta}.precio_compra`];
                  return (
                    <li key={linea.producto.id} className="space-y-3 px-3 py-3">
                      <div className="flex items-start gap-3">
                        <ImagenProducto
                          src={linea.producto.imagen_url}
                          nombre={linea.producto.nombre}
                        />
                        <div className="min-w-0 flex-1">
                          <p className="break-words text-sm font-medium">{linea.producto.nombre}</p>
                          <p className="break-words text-xs text-muted-foreground">
                            {[linea.producto.marca, linea.producto.peso].filter(Boolean).join(" · ")}
                          </p>
                        </div>
                        <p className="shrink-0 text-sm font-medium tabular-nums">
                          {formatearPesos((linea.cantidad ?? 0) * (linea.precio ?? 0))}
                        </p>
                      </div>
                      {errorProducto && (
                        <p className="text-[12.5px] text-estado-error-foreground">{errorProducto}</p>
                      )}
                      <div className="grid grid-cols-2 gap-3">
                        <Campo id={`compra-cantidad-${indice}`} etiqueta="Unidades" error={errorCantidad}>
                          <div className="flex items-center gap-1">
                            <button
                              type="button"
                              aria-label={`Quitar una unidad de ${linea.producto.nombre}`}
                              onClick={() =>
                                cambiarLinea(indice, {
                                  cantidad: Math.max(1, (linea.cantidad ?? 1) - 1),
                                })
                              }
                              className={cn(claseBoton.fantasma, "shrink-0")}
                            >
                              <Minus className="size-4" strokeWidth={2} aria-hidden="true" />
                            </button>
                            <CampoCantidad
                              id={`compra-cantidad-${indice}`}
                              valor={linea.cantidad}
                              onCambio={(cantidad) => cambiarLinea(indice, { cantidad })}
                              error={errorCantidad}
                              className="min-w-0 px-2 text-center"
                            />
                            <button
                              type="button"
                              aria-label={`Agregar una unidad de ${linea.producto.nombre}`}
                              onClick={() =>
                                cambiarLinea(indice, { cantidad: (linea.cantidad ?? 0) + 1 })
                              }
                              className={cn(claseBoton.fantasma, "shrink-0")}
                            >
                              <Plus className="size-4" strokeWidth={2} aria-hidden="true" />
                            </button>
                          </div>
                        </Campo>
                        <Campo
                          id={`compra-precio-${indice}`}
                          etiqueta="Precio c/u"
                          error={errorPrecio}
                        >
                          <CampoMonto
                            id={`compra-precio-${indice}`}
                            valor={linea.precio}
                            onCambio={(precio) => cambiarLinea(indice, { precio })}
                            error={errorPrecio}
                          />
                        </Campo>
                      </div>
                      <div className="flex justify-end">
                        <button
                          type="button"
                          onClick={() => quitar(indice)}
                          className="inline-flex h-10 items-center gap-1.5 rounded-lg px-2 text-sm text-muted-foreground hover:text-foreground"
                        >
                          <Trash2 className="size-4" strokeWidth={1.5} aria-hidden="true" />
                          Quitar
                        </button>
                      </div>
                    </li>
                  );
                })}
              </ul>
            )}

            {lineas.length > 0 && (
              <Nota>
                La compra queda por recibir. Las unidades suben al inventario cuando registres su
                llegada y la revisión de calidad.
              </Nota>
            )}
          </section>
        </form>
      )}
    </PanelLateral>
  );
}
