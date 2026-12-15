"use client";

import { useState, type FormEvent } from "react";
import { LoaderCircle, PackageCheck } from "lucide-react";

import { api, ApiError, type Compra, type LineaCompra } from "@/lib/api";
import { formatearFechaHora, formatearPesos } from "@/lib/formato";
import { cn } from "@/lib/utils";

import { BadgeCompra } from "../estado-pedido";
import { Campo, claseBoton, claseCampo, claseCampoError, Nota, propsError } from "../formulario";
import { PanelLateral } from "../panel-lateral";
import { ImagenProducto } from "../productos/imagen-producto";
import { CampoCantidad } from "./campo-cantidad";

type Vista = "detalle" | "llegada";
type Errores = Record<string, string | undefined>;
type LineaLlegada = { recibida: number | null; aprobada: number | null; observaciones: string };

/** Mismos textos que la API (backend/reglas/compras.py y backend/schemas/compras.py). */
const MENSAJES = {
  recibida: "Escribe cuántas unidades llegaron.",
  aprobada: "Escribe cuántas unidades pasan la revisión de calidad.",
  recibidasDeMas: (compradas: number) =>
    `No pueden llegar más unidades de las compradas (${compradas}). Si llegaron más, regístralas en otra compra.`,
  aprobadasDeMas: (recibidas: number) =>
    `No pueden pasar la revisión más unidades de las que llegaron (${recibidas}).`,
  observaciones: "Cuenta por qué se rechazaron las unidades.",
  vacia: "Registra al menos una unidad que haya llegado.",
  red: "No pudimos registrar la llegada. Revisa tu conexión e inténtalo de nuevo.",
};

const plural = (n: number, uno: string, varios: string) => (n === 1 ? uno : varios);

/** Cuentas provisionales de una línea mientras se escribe; las definitivas las da la API. */
function cuentas(comprada: number, linea: LineaLlegada) {
  const recibida = linea.recibida ?? 0;
  const aprobada = Math.min(linea.aprobada ?? 0, recibida);
  return {
    suben: aprobada,
    faltan: Math.max(comprada - recibida, 0),
    rechazadas: Math.max(recibida - aprobada, 0),
  };
}

/** "Faltan 3 · 2 rechazadas": solo lo que no es cero. */
function novedades(faltan: number, rechazadas: number, pasado = false): string[] {
  const partes: string[] = [];
  if (faltan > 0) partes.push(`${pasado ? plural(faltan, "faltó", "faltaron") : plural(faltan, "falta", "faltan")} ${faltan}`);
  if (rechazadas > 0) partes.push(`${rechazadas} ${plural(rechazadas, "rechazada", "rechazadas")}`);
  return partes;
}

/** Se parte de "llegó todo y todo pasó la revisión"; la Dueña corrige lo que no. */
function lineasIniciales(compra: Compra): LineaLlegada[] {
  return compra.lineas.map((l) => ({
    recibida: l.cantidad_comprada,
    aprobada: l.cantidad_comprada,
    observaciones: "",
  }));
}

/**
 * Detalle de una compra y su llegada (HU07). Mientras está por recibir ofrece "Registrar llegada":
 * por producto, cuántas unidades llegaron y cuántas pasan la revisión de calidad. Solo las
 * aprobadas suben al inventario; lo que faltó o se rechazó queda en la compra.
 */
export function PanelCompra({
  compra,
  vistaInicial = "detalle",
  onCerrar,
  onLlegada,
}: {
  compra: Compra;
  vistaInicial?: Vista;
  onCerrar: () => void;
  onLlegada: (compra: Compra) => void;
}) {
  const [vista, setVista] = useState<Vista>(vistaInicial);
  const [lineas, setLineas] = useState<LineaLlegada[]>(() => lineasIniciales(compra));
  const [errores, setErrores] = useState<Errores>({});
  const [guardando, setGuardando] = useState(false);
  const actual = compra;

  function cambiar(indice: number, cambio: Partial<LineaLlegada>) {
    setLineas((ls) =>
      ls.map((l, i) => {
        if (i !== indice) return l;
        const nueva = { ...l, ...cambio };
        if ("recibida" in cambio) {
          // Mientras no se toque lo aprobado, sigue a lo recibido; nunca queda por encima.
          const seguia = l.aprobada === l.recibida;
          const sePasa =
            nueva.recibida !== null && nueva.aprobada !== null && nueva.aprobada > nueva.recibida;
          if (seguia || sePasa) nueva.aprobada = nueva.recibida;
        }
        return nueva;
      }),
    );
    setErrores((e) => ({
      form: e.form,
      ...Object.fromEntries(
        Object.entries(e).filter(([clave]) => !clave.startsWith(`lineas.${indice}.`) && clave !== "lineas"),
      ),
    }));
  }

  async function guardar(evento?: FormEvent) {
    evento?.preventDefault();
    const nuevos: Errores = {};
    lineas.forEach((l, i) => {
      const comprada = actual.lineas[i].cantidad_comprada;
      const ruta = `lineas.${i}`;
      if (l.recibida === null) nuevos[`${ruta}.cantidad_recibida`] = MENSAJES.recibida;
      else if (l.recibida > comprada)
        nuevos[`${ruta}.cantidad_recibida`] = MENSAJES.recibidasDeMas(comprada);
      if (l.aprobada === null) nuevos[`${ruta}.cantidad_aprobada`] = MENSAJES.aprobada;
      else if (l.recibida !== null && l.aprobada > l.recibida)
        nuevos[`${ruta}.cantidad_aprobada`] = MENSAJES.aprobadasDeMas(l.recibida);
      if (cuentas(comprada, l).rechazadas > 0 && !l.observaciones.trim())
        nuevos[`${ruta}.observaciones`] = MENSAJES.observaciones;
    });
    if (lineas.every((l) => (l.recibida ?? 0) === 0)) nuevos.lineas = MENSAJES.vacia;
    setErrores(nuevos);
    if (Object.keys(nuevos).length > 0) return;

    setGuardando(true);
    try {
      const recibida = await api.registrarLlegada(actual.id, {
        lineas: actual.lineas.map((linea, i) => ({
          producto_id: linea.producto_id,
          cantidad_recibida: lineas[i].recibida,
          cantidad_aprobada: lineas[i].aprobada,
          observaciones: lineas[i].observaciones.trim() || null,
        })),
      });
      onLlegada(recibida);
    } catch (error) {
      if (error instanceof ApiError && error.status === 422) setErrores(error.paths);
      else if (error instanceof ApiError && error.status === 409) setErrores({ form: error.message });
      else setErrores({ form: MENSAJES.red });
      setGuardando(false);
    }
  }

  const totales = actual.lineas.reduce(
    (suma, linea, i) => {
      const c = cuentas(linea.cantidad_comprada, lineas[i] ?? { recibida: 0, aprobada: 0, observaciones: "" });
      return {
        suben: suma.suben + c.suben,
        faltan: suma.faltan + c.faltan,
        rechazadas: suma.rechazadas + c.rechazadas,
      };
    },
    { suben: 0, faltan: 0, rechazadas: 0 },
  );
  const conNovedades = totales.faltan > 0 || totales.rechazadas > 0;

  const pie =
    vista === "llegada" ? (
      <div className="flex items-center justify-between gap-4">
        <div className="min-w-0" aria-live="polite">
          <p className="text-xs text-muted-foreground">
            {plural(totales.suben, "Unidad que sube", "Unidades que suben")} al inventario
          </p>
          <p className="font-serif text-2xl font-semibold tabular-nums">{totales.suben}</p>
          <p className="text-xs text-muted-foreground">
            {conNovedades
              ? `${novedades(totales.faltan, totales.rechazadas).join(" · ")}: quedará con novedades`
              : "Llegó todo y pasó la revisión"}
          </p>
        </div>
        <button
          type="submit"
          form="form-registrar-llegada"
          disabled={guardando}
          className={cn(claseBoton.principal, "h-11 shrink-0")}
        >
          {guardando && (
            <LoaderCircle className="size-[18px] animate-spin" strokeWidth={2} aria-hidden="true" />
          )}
          {guardando ? "Guardando…" : "Registrar llegada"}
        </button>
      </div>
    ) : actual.estado === "por_recibir" ? (
      <button
        type="button"
        onClick={() => setVista("llegada")}
        className={cn(claseBoton.principal, "h-11 w-full")}
      >
        <PackageCheck className="size-[18px]" strokeWidth={2} aria-hidden="true" />
        Registrar llegada
      </button>
    ) : undefined;

  return (
    <PanelLateral
      abierto
      onCerrar={onCerrar}
      sobretitulo={`Compra #${actual.id}`}
      titulo={vista === "llegada" ? "Registrar llegada" : actual.proveedor.nombre}
      pie={pie}
    >
      {vista === "detalle" && <Detalle compra={actual} />}

      {vista === "llegada" && (
        <form id="form-registrar-llegada" noValidate onSubmit={guardar} className="space-y-5">
          {errores.form && <Nota tono="error">{errores.form}</Nota>}
          {errores.lineas && <Nota tono="error">{errores.lineas}</Nota>}
          <p className="text-sm text-muted-foreground">
            Compra a <span className="font-medium text-foreground">{actual.proveedor.nombre}</span>.
            Escribe cuántas unidades llegaron de cada producto y cuántas pasan la revisión de
            calidad. Solo las que pasan suben al inventario.
          </p>

          <ul className="space-y-4">
            {actual.lineas.map((linea, indice) => {
              const valores = lineas[indice];
              const c = cuentas(linea.cantidad_comprada, valores);
              const ruta = `lineas.${indice}`;
              const errorRecibida = errores[`${ruta}.cantidad_recibida`];
              const errorAprobada = errores[`${ruta}.cantidad_aprobada`];
              const errorObservaciones = errores[`${ruta}.observaciones`];
              const errorProducto = errores[`${ruta}.producto_id`];
              const extra = novedades(c.faltan, c.rechazadas);
              return (
                <li key={linea.producto_id} className="space-y-3 rounded-lg border border-border px-3 py-3">
                  <Encabezado linea={linea} />
                  {errorProducto && (
                    <p className="text-[12.5px] text-estado-error-foreground">{errorProducto}</p>
                  )}
                  {/* Etiquetas cortas: en celular caben en una línea y los dos campos quedan parejos. */}
                  <div className="grid grid-cols-2 gap-3">
                    <Campo id={`llegada-recibida-${indice}`} etiqueta="Llegaron" error={errorRecibida}>
                      <CampoCantidad
                        id={`llegada-recibida-${indice}`}
                        valor={valores.recibida}
                        onCambio={(recibida) => cambiar(indice, { recibida })}
                        error={errorRecibida}
                      />
                    </Campo>
                    <Campo
                      id={`llegada-aprobada-${indice}`}
                      etiqueta="Pasan la revisión"
                      error={errorAprobada}
                    >
                      <CampoCantidad
                        id={`llegada-aprobada-${indice}`}
                        valor={valores.aprobada}
                        onCambio={(aprobada) => cambiar(indice, { aprobada })}
                        error={errorAprobada}
                      />
                    </Campo>
                  </div>
                  <div className="flex flex-wrap items-center justify-between gap-x-3 gap-y-1">
                    <p className="text-xs text-muted-foreground">
                      Suben <span className="font-medium tabular-nums text-foreground">{c.suben}</span>
                      {extra.length > 0 && ` · ${extra.join(" · ")}`}
                    </p>
                    {valores.recibida !== 0 && (
                      <button
                        type="button"
                        onClick={() => cambiar(indice, { recibida: 0, aprobada: 0 })}
                        className="inline-flex h-9 items-center rounded-lg px-2 text-xs font-medium text-primary hover:underline"
                      >
                        No llegó ninguna
                      </button>
                    )}
                  </div>
                  {c.rechazadas > 0 && (
                    <Campo
                      id={`llegada-observaciones-${indice}`}
                      etiqueta="¿Por qué se rechazaron?"
                      obligatorio
                      error={errorObservaciones}
                    >
                      <textarea
                        {...propsError(`llegada-observaciones-${indice}`, errorObservaciones)}
                        rows={2}
                        maxLength={300}
                        placeholder="Ej. dos llegaron con la tapa rota"
                        value={valores.observaciones}
                        onChange={(e) => cambiar(indice, { observaciones: e.target.value })}
                        className={cn(claseCampo, "h-auto py-2.5", errorObservaciones && claseCampoError)}
                      />
                    </Campo>
                  )}
                </li>
              );
            })}
          </ul>

          <div className="flex justify-start">
            <button type="button" onClick={() => setVista("detalle")} className={claseBoton.secundario}>
              Volver al detalle
            </button>
          </div>
        </form>
      )}
    </PanelLateral>
  );
}

function Encabezado({ linea }: { linea: LineaCompra }) {
  return (
    <div className="flex items-start gap-3">
      <ImagenProducto src={linea.imagen_url} nombre={linea.nombre} />
      <div className="min-w-0 flex-1">
        <p className="break-words text-sm font-medium">{linea.nombre}</p>
        <p className="break-words text-xs text-muted-foreground">
          {[linea.marca, linea.peso].filter(Boolean).join(" · ")}
        </p>
        <p className="text-xs text-muted-foreground">
          Compradas <span className="font-medium tabular-nums text-foreground">{linea.cantidad_comprada}</span>
          {" · "}
          <span className="whitespace-nowrap tabular-nums">{formatearPesos(linea.precio_compra)} c/u</span>
        </p>
      </div>
      <p className="shrink-0 text-sm font-medium tabular-nums">{formatearPesos(linea.subtotal)}</p>
    </div>
  );
}

function Detalle({ compra }: { compra: Compra }) {
  const recibida = compra.estado !== "por_recibir";
  const extra = novedades(compra.unidades_faltantes ?? 0, compra.unidades_rechazadas ?? 0, true);
  return (
    <div className="space-y-6">
      <div className="space-y-2">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <BadgeCompra estado={compra.estado} />
          <p className="font-serif text-2xl font-semibold tabular-nums">{formatearPesos(compra.total)}</p>
        </div>
        <p className="text-sm text-muted-foreground">
          {compra.unidades_compradas} {plural(compra.unidades_compradas, "unidad", "unidades")} de{" "}
          {compra.lineas.length} {plural(compra.lineas.length, "producto", "productos")}
        </p>
        <p className="text-sm text-muted-foreground">
          Registrada el {formatearFechaHora(compra.creada_en)}
          {compra.registrada_por && ` por ${compra.registrada_por}`}
        </p>
        {recibida && compra.recibida_en && (
          <p className="text-sm text-muted-foreground">
            Llegó el {formatearFechaHora(compra.recibida_en)}
            {compra.recibida_por && ` · la recibió ${compra.recibida_por}`}
          </p>
        )}
      </div>

      {recibida ? (
        <Nota tono={extra.length > 0 ? "advertencia" : "informacion"}>
          Subieron {compra.unidades_aprobadas} {plural(compra.unidades_aprobadas ?? 0, "unidad", "unidades")} al
          inventario{extra.length > 0 ? `; ${extra.join(" y ")}.` : ". Llegó todo y pasó la revisión."}
        </Nota>
      ) : (
        <Nota>
          Cuando lleguen los productos, registra la llegada: las unidades que pasen la revisión de
          calidad suben al inventario.
        </Nota>
      )}

      <section aria-labelledby="titulo-productos-detalle" className="space-y-3">
        <h3 id="titulo-productos-detalle" className="text-sm font-semibold">
          Productos
        </h3>
        <ul className="divide-y divide-border-soft rounded-lg border border-border">
          {compra.lineas.map((linea) => (
            <li key={linea.producto_id} className="space-y-2 px-3 py-3">
              <Encabezado linea={linea} />
              {linea.cantidad_recibida !== null && (
                <dl className="grid grid-cols-2 gap-x-3 gap-y-1 text-xs sm:grid-cols-4">
                  <Dato termino="Llegaron" valor={linea.cantidad_recibida} />
                  <Dato termino="Pasaron" valor={linea.cantidad_aprobada ?? 0} />
                  <Dato termino="Faltaron" valor={linea.cantidad_faltante ?? 0} alerta />
                  <Dato termino="Rechazadas" valor={linea.cantidad_rechazada ?? 0} alerta />
                </dl>
              )}
              {linea.observaciones && (
                <p className="break-words text-xs text-muted-foreground">
                  Revisión de calidad: {linea.observaciones}
                </p>
              )}
            </li>
          ))}
        </ul>
      </section>
    </div>
  );
}

function Dato({ termino, valor, alerta }: { termino: string; valor: number; alerta?: boolean }) {
  return (
    <div className="flex items-baseline justify-between gap-2 rounded-md bg-muted px-2 py-1.5">
      <dt className="text-muted-foreground">{termino}</dt>
      <dd
        className={cn(
          "font-medium tabular-nums",
          alerta && valor > 0 && "text-estado-advertencia-foreground",
        )}
      >
        {valor}
      </dd>
    </div>
  );
}
