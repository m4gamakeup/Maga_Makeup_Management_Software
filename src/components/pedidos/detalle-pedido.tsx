"use client";

import { useCallback, useEffect, useState, type FormEvent, type ReactNode } from "react";
import Link from "next/link";
import { CircleAlert, CircleCheck, LoaderCircle, PackageCheck, RotateCw, Truck } from "lucide-react";

import {
  api,
  ApiError,
  type Id,
  type ModalidadEntrega,
  type Pedido,
  type VerificacionDespacho,
} from "@/lib/api";
import { formatearFechaHora, formatearPesos, formatearTelefono } from "@/lib/formato";
import { cn } from "@/lib/utils";

import { BadgeInventario, EstadoPedido } from "../estado-pedido";
import {
  Campo,
  CampoMonto,
  claseBoton,
  claseCampo,
  claseCampoError,
  ControlSegmentado,
  Nota,
  propsError,
} from "../formulario";
import { useCurrentUser } from "../session-panel";

type Carga =
  | { tipo: "cargando" }
  | { tipo: "listo"; pedido: Pedido; revision: VerificacionDespacho }
  | { tipo: "no_existe" }
  | { tipo: "error" };

type Campos =
  | "modalidad_entrega"
  | "fecha_entrega_acordada"
  | "direccion_entrega"
  | "costo_envio"
  | "repartidor_nombre"
  | "repartidor_telefono";
type Errores = Partial<Record<Campos | "form", string>>;

const MODALIDADES: { valor: ModalidadEntrega; texto: string }[] = [
  { valor: "domicilio", texto: "Domicilio" },
  { valor: "bodega", texto: "Recoge en bodega" },
];

const RED = "No pudimos guardar. Revisa tu conexión e inténtalo de nuevo.";

/** "2026-12-16T15:30" en hora de Colombia (UTC−5, sin horario de verano), para datetime-local. */
function aCampoFecha(iso: string | null): string {
  if (!iso) return "";
  const colombia = new Date(new Date(iso).getTime() - 5 * 60 * 60 * 1000);
  return colombia.toISOString().slice(0, 16);
}

/**
 * Detalle del pedido con su despacho y entrega (HU08). Muestra la revisión que hace el backend
 * antes de despachar (pago, existencias de hoy y condiciones de entrega) y deja a la Dueña
 * completar la entrega, despachar o marcar listo para recoger, y registrar la entrega.
 */
export function DetallePedido({
  pedidoId,
  onCambio,
}: {
  pedidoId: Id;
  onCambio: (mensaje: string) => void;
}) {
  const usuario = useCurrentUser();
  const puedeActuar = usuario?.role === "duena" || usuario?.role === "admin";
  const [carga, setCarga] = useState<Carga>({ tipo: "cargando" });

  const cargar = useCallback(
    async (signal?: AbortSignal, silencioso = false) => {
      if (!silencioso) setCarga({ tipo: "cargando" });
      try {
        const [pedido, revision] = await Promise.all([
          api.pedido(pedidoId, { signal, cache: "no-store" }),
          api.verificarDespacho(pedidoId, { signal, cache: "no-store" }),
        ]);
        setCarga({ tipo: "listo", pedido, revision });
      } catch (error) {
        if (signal?.aborted) return;
        setCarga(
          error instanceof ApiError && error.status === 404 ? { tipo: "no_existe" } : { tipo: "error" },
        );
      }
    },
    [pedidoId],
  );

  useEffect(() => {
    const control = new AbortController();
    // eslint-disable-next-line react-hooks/set-state-in-effect -- carga inicial desde la API
    void cargar(control.signal);
    return () => control.abort();
  }, [cargar]);

  if (carga.tipo === "cargando")
    return (
      <div className="space-y-3" aria-label="Cargando pedido">
        {Array.from({ length: 4 }, (_, i) => (
          <div key={i} className="h-16 animate-pulse rounded-lg bg-muted" />
        ))}
      </div>
    );
  if (carga.tipo === "no_existe") return <Nota tono="error">Este pedido no existe.</Nota>;
  if (carga.tipo === "error")
    return (
      <div className="space-y-3">
        <Nota tono="error">No pudimos cargar el pedido.</Nota>
        <button type="button" onClick={() => void cargar()} className={claseBoton.secundario}>
          <RotateCw className="size-[18px]" strokeWidth={1.5} aria-hidden="true" />
          Reintentar
        </button>
      </div>
    );

  const { pedido, revision } = carga;
  const recargar = () => void cargar(undefined, true);

  return (
    <div className="space-y-6">
      <Resumen pedido={pedido} />
      <Productos pedido={pedido} />
      <section aria-labelledby="entrega-titulo" className="space-y-4 border-t border-border-soft pt-5">
        <h3 id="entrega-titulo" className="font-serif text-lg font-semibold">
          Entrega
        </h3>
        {revision.accion === "entregar" ? (
          <Entregar pedido={pedido} puedeActuar={puedeActuar} onHecho={(m) => (onCambio(m), recargar())} />
        ) : revision.estado === "entregado" || revision.estado === "cerrado" ? (
          <DatosEntrega pedido={pedido}>
            {pedido.entregado_en && (
              <Dato etiqueta="Entregado">{formatearFechaHora(pedido.entregado_en)}</Dato>
            )}
          </DatosEntrega>
        ) : (
          <Despacho
            pedido={pedido}
            revision={revision}
            puedeActuar={puedeActuar}
            onGuardado={recargar}
            onDespachado={(m) => (onCambio(m), recargar())}
          />
        )}
      </section>
    </div>
  );
}

function Resumen({ pedido }: { pedido: Pedido }) {
  return (
    <section className="space-y-3">
      <div className="flex flex-wrap gap-1.5">
        <EstadoPedido estado={pedido.estado} />
        {pedido.estado_pago && <EstadoPedido estado={pedido.estado_pago} />}
        {pedido.requiere_compra && <BadgeInventario valor="requiere_compra" />}
      </div>
      <dl className="grid grid-cols-2 gap-x-4 gap-y-2 text-sm">
        <Dato etiqueta="Cliente">
          <span className="block break-words font-medium">{pedido.cliente.nombre}</span>
          <span className="block text-xs tabular-nums text-muted-foreground">
            {formatearTelefono(pedido.cliente.telefono)}
          </span>
        </Dato>
        <Dato etiqueta="Total">
          <span className="font-medium tabular-nums">{formatearPesos(pedido.total)}</span>
        </Dato>
        <Dato etiqueta="Pago">{pedido.modalidad_pago === "contado" ? "Contado" : "Crédito"}</Dato>
        <Dato etiqueta="Registrado">{formatearFechaHora(pedido.creado_en)}</Dato>
      </dl>
      {pedido.modalidad_pago === "credito" && (
        <Link
          href={`/cartera/clientes/${pedido.cliente.id}`}
          className="inline-block text-[13px] font-medium text-primary underline-offset-2 hover:underline"
        >
          Ver estado de cuenta del cliente
        </Link>
      )}
    </section>
  );
}

function Productos({ pedido }: { pedido: Pedido }) {
  return (
    <section aria-label="Productos" className="rounded-lg border border-border-soft">
      <ul className="divide-y divide-border-soft">
        {pedido.lineas.map((linea) => (
          <li key={linea.producto_id} className="flex items-start justify-between gap-3 px-3 py-2.5 text-sm">
            <span className="min-w-0">
              <span className="block break-words font-medium">{linea.nombre}</span>
              <span className="block break-words text-xs text-muted-foreground">
                {[linea.marca, linea.peso].filter(Boolean).join(" · ")} ·{" "}
                <span className="tabular-nums">
                  {linea.cantidad} × {formatearPesos(linea.valor_unitario)}
                </span>
              </span>
            </span>
            <span className="shrink-0 font-medium tabular-nums">{formatearPesos(linea.subtotal)}</span>
          </li>
        ))}
      </ul>
    </section>
  );
}

function Dato({ etiqueta, children }: { etiqueta: string; children: ReactNode }) {
  return (
    <div className="min-w-0">
      <dt className="text-xs text-muted-foreground">{etiqueta}</dt>
      <dd className="mt-0.5 break-words">{children}</dd>
    </div>
  );
}

function DatosEntrega({ pedido, children }: { pedido: Pedido; children?: ReactNode }) {
  return (
    <dl className="grid grid-cols-2 gap-x-4 gap-y-3 text-sm">
      <Dato etiqueta="Modalidad">
        {pedido.modalidad_entrega === "domicilio"
          ? "Domicilio"
          : pedido.modalidad_entrega === "bodega"
            ? "Recoge en bodega"
            : "Sin definir"}
      </Dato>
      <Dato etiqueta="Fecha y hora acordadas">
        {pedido.fecha_entrega_acordada ? formatearFechaHora(pedido.fecha_entrega_acordada) : "Sin definir"}
      </Dato>
      {pedido.modalidad_entrega === "domicilio" && (
        <>
          <Dato etiqueta="Dirección">{pedido.direccion_entrega ?? "Sin definir"}</Dato>
          <Dato etiqueta="Costo del envío">
            <span className="tabular-nums">
              {pedido.costo_envio == null ? "Sin definir" : formatearPesos(pedido.costo_envio)}
            </span>
          </Dato>
          <Dato etiqueta="Repartidor">
            {pedido.repartidor_nombre ? (
              <>
                {pedido.repartidor_nombre}
                {pedido.repartidor_telefono && (
                  <span className="block text-xs tabular-nums text-muted-foreground">
                    {formatearTelefono(pedido.repartidor_telefono)}
                  </span>
                )}
              </>
            ) : (
              "Sin asignar"
            )}
          </Dato>
        </>
      )}
      {children}
    </dl>
  );
}

/** Una fila de la revisión: ✓ si está listo, ✗ con el motivo si no (E3, E4, E5). */
function Revision({ ok, titulo, children }: { ok: boolean; titulo: string; children?: ReactNode }) {
  const Icono = ok ? CircleCheck : CircleAlert;
  return (
    <li className="flex items-start gap-2.5 px-3 py-2.5 text-sm">
      <Icono
        className={cn(
          "mt-0.5 size-[18px] shrink-0",
          ok ? "text-estado-exito-foreground" : "text-estado-error-foreground",
        )}
        strokeWidth={1.75}
        aria-hidden="true"
      />
      <span className="min-w-0">
        <span className="block font-medium">
          <span className="sr-only">{ok ? "Listo: " : "Pendiente: "}</span>
          {titulo}
        </span>
        {children && <span className="block text-[12.5px] text-muted-foreground">{children}</span>}
      </span>
    </li>
  );
}

function Despacho({
  pedido,
  revision,
  puedeActuar,
  onGuardado,
  onDespachado,
}: {
  pedido: Pedido;
  revision: VerificacionDespacho;
  puedeActuar: boolean;
  onGuardado: () => void;
  onDespachado: (mensaje: string) => void;
}) {
  const [despachando, setDespachando] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const condiciones = revision.condiciones_faltantes;

  async function despachar() {
    setDespachando(true);
    setError(null);
    try {
      const resultado = await api.despachar(pedido.id);
      onDespachado(
        resultado.estado === "despachado"
          ? `Pedido #${pedido.id} despachado.`
          : `Pedido #${pedido.id} listo para recoger.`,
      );
    } catch (causa) {
      setError(causa instanceof ApiError && causa.status === 409 ? causa.message : RED);
    } finally {
      setDespachando(false);
    }
  }

  return (
    <>
      <ul aria-label="Revisión antes de despachar" className="divide-y divide-border-soft rounded-lg border border-border-soft">
        <Revision ok={revision.pago_pendiente === null} titulo="Pago">
          {revision.pago_pendiente ?? "Al día."}
        </Revision>
        <Revision ok={revision.faltantes.length === 0} titulo="Existencias">
          {revision.faltantes.length === 0
            ? "Hay unidades de todos los productos."
            : revision.faltantes
                .map((f) => `${f.nombre}: hay ${f.existencia}, faltan ${f.faltan}`)
                .join(" · ")}
        </Revision>
        <Revision ok={condiciones.length === 0} titulo="Condiciones de entrega">
          {condiciones.length === 0
            ? "Modalidad, fecha y hora completas."
            : condiciones.map((c) => c.mensaje).join(" ")}
        </Revision>
      </ul>

      {puedeActuar ? (
        <FormularioEntrega key={pedido.id} pedido={pedido} unidades={revision.unidades} onGuardado={onGuardado} />
      ) : (
        <DatosEntrega pedido={pedido} />
      )}

      {error && <Nota tono="error">{error}</Nota>}
      {puedeActuar && revision.accion && (
        <div className="flex justify-end">
          <button
            type="button"
            onClick={() => void despachar()}
            disabled={!revision.puede_despachar || despachando}
            className={claseBoton.principal}
          >
            {despachando ? (
              <LoaderCircle className="size-[18px] animate-spin" strokeWidth={2} aria-hidden="true" />
            ) : revision.accion === "despachar" ? (
              <Truck className="size-[18px]" strokeWidth={1.5} aria-hidden="true" />
            ) : (
              <PackageCheck className="size-[18px]" strokeWidth={1.5} aria-hidden="true" />
            )}
            {revision.accion === "despachar" ? "Despachar" : "Marcar listo para recoger"}
          </button>
        </div>
      )}
      {puedeActuar && revision.accion && !revision.puede_despachar && (
        <p className="text-right text-[12.5px] text-muted-foreground">
          Se habilita cuando la revisión esté completa.
        </p>
      )}
    </>
  );
}

function FormularioEntrega({
  pedido,
  unidades,
  onGuardado,
}: {
  pedido: Pedido;
  unidades: number;
  onGuardado: () => void;
}) {
  const [modalidad, setModalidad] = useState<ModalidadEntrega | null>(pedido.modalidad_entrega);
  const [fecha, setFecha] = useState(aCampoFecha(pedido.fecha_entrega_acordada));
  const [direccion, setDireccion] = useState(pedido.direccion_entrega ?? "");
  const [costo, setCosto] = useState<number | null>(pedido.costo_envio ?? null);
  const [repartidor, setRepartidor] = useState(pedido.repartidor_nombre ?? "");
  const [telefono, setTelefono] = useState(pedido.repartidor_telefono ?? "");
  const [errores, setErrores] = useState<Errores>({});
  const [guardando, setGuardando] = useState(false);
  const [guardado, setGuardado] = useState(false);
  const domicilio = modalidad === "domicilio";

  function limpiar(campo: Campos) {
    setErrores((x) => ({ ...x, [campo]: undefined, form: undefined }));
    setGuardado(false);
  }

  async function guardar(evento: FormEvent<HTMLFormElement>) {
    evento.preventDefault();
    setGuardando(true);
    setErrores({});
    try {
      await api.guardarEntrega(pedido.id, {
        modalidad_entrega: modalidad,
        // La fecha se escribe en hora de Colombia (UTC−5, sin horario de verano).
        fecha_entrega_acordada: fecha ? `${fecha}:00-05:00` : null,
        direccion_entrega: domicilio ? direccion.trim() || null : null,
        costo_envio: domicilio ? costo : 0,
        repartidor_nombre: domicilio ? repartidor.trim() || null : null,
        repartidor_telefono: domicilio ? telefono.trim() || null : null,
      });
      setGuardado(true);
      onGuardado();
    } catch (error) {
      if (error instanceof ApiError && error.status === 422) setErrores(error.fields);
      else if (error instanceof ApiError && error.status === 409) setErrores({ form: error.message });
      else setErrores({ form: RED });
    } finally {
      setGuardando(false);
    }
  }

  return (
    <form noValidate onSubmit={guardar} className="space-y-4 rounded-lg bg-muted/60 p-4">
      {errores.form && <Nota tono="error">{errores.form}</Nota>}
      <ControlSegmentado
        nombre="entrega-modalidad"
        etiqueta="Modalidad de entrega"
        opciones={MODALIDADES}
        valor={modalidad}
        onCambio={(nueva) => {
          setModalidad(nueva);
          limpiar("modalidad_entrega");
        }}
        error={errores.modalidad_entrega}
      />
      <Campo
        id="entrega-fecha"
        etiqueta={domicilio ? "Fecha y hora de entrega" : "Fecha y hora de recogida"}
        obligatorio
        error={errores.fecha_entrega_acordada}
      >
        <input
          {...propsError("entrega-fecha", errores.fecha_entrega_acordada)}
          type="datetime-local"
          value={fecha}
          onChange={(e) => {
            setFecha(e.target.value);
            limpiar("fecha_entrega_acordada");
          }}
          className={cn(claseCampo, "tabular-nums", errores.fecha_entrega_acordada && claseCampoError)}
        />
      </Campo>
      {domicilio && (
        <>
          <Campo id="entrega-direccion" etiqueta="Dirección de entrega" obligatorio error={errores.direccion_entrega}>
            <input
              {...propsError("entrega-direccion", errores.direccion_entrega)}
              autoComplete="off"
              value={direccion}
              onChange={(e) => {
                setDireccion(e.target.value);
                limpiar("direccion_entrega");
              }}
              className={cn(claseCampo, errores.direccion_entrega && claseCampoError)}
            />
          </Campo>
          <Campo
            id="entrega-costo"
            etiqueta="Costo del envío"
            obligatorio
            error={errores.costo_envio}
            ayuda={
              unidades < 2
                ? "Se suma al pedido del cliente: compró menos de 2 unidades."
                : "Lo asume la Dueña: el pedido tiene 2 unidades o más."
            }
          >
            <CampoMonto
              id="entrega-costo"
              valor={costo}
              onCambio={(nuevo) => {
                setCosto(nuevo);
                limpiar("costo_envio");
              }}
              error={errores.costo_envio}
            />
          </Campo>
          <div className="grid gap-4 sm:grid-cols-2">
            <Campo id="entrega-repartidor" etiqueta="Repartidor" error={errores.repartidor_nombre} ayuda="Opcional.">
              <input
                {...propsError("entrega-repartidor", errores.repartidor_nombre)}
                autoComplete="off"
                value={repartidor}
                onChange={(e) => {
                  setRepartidor(e.target.value);
                  limpiar("repartidor_nombre");
                }}
                className={cn(claseCampo, errores.repartidor_nombre && claseCampoError)}
              />
            </Campo>
            <Campo id="entrega-telefono" etiqueta="Teléfono del repartidor" error={errores.repartidor_telefono} ayuda="Opcional.">
              <input
                {...propsError("entrega-telefono", errores.repartidor_telefono)}
                inputMode="tel"
                autoComplete="off"
                value={telefono}
                onChange={(e) => {
                  setTelefono(e.target.value);
                  limpiar("repartidor_telefono");
                }}
                className={cn(claseCampo, "tabular-nums", errores.repartidor_telefono && claseCampoError)}
              />
            </Campo>
          </div>
        </>
      )}
      <div className="flex flex-wrap items-center justify-end gap-3">
        {guardado && <span className="text-[12.5px] text-muted-foreground">Condiciones guardadas.</span>}
        <button type="submit" disabled={guardando} className={claseBoton.secundario}>
          {guardando && <LoaderCircle className="size-4 animate-spin" strokeWidth={2} aria-hidden="true" />}
          Guardar condiciones
        </button>
      </div>
    </form>
  );
}

function Entregar({
  pedido,
  puedeActuar,
  onHecho,
}: {
  pedido: Pedido;
  puedeActuar: boolean;
  onHecho: (mensaje: string) => void;
}) {
  const [guardando, setGuardando] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function entregar() {
    setGuardando(true);
    setError(null);
    try {
      await api.entregar(pedido.id);
      onHecho(`Pedido #${pedido.id} entregado.`);
    } catch (causa) {
      setError(causa instanceof ApiError && causa.status === 409 ? causa.message : RED);
      setGuardando(false);
    }
  }

  return (
    <>
      <DatosEntrega pedido={pedido}>
        {pedido.despachado_en && (
          <Dato etiqueta={pedido.estado === "despachado" ? "Despachado" : "Listo desde"}>
            {formatearFechaHora(pedido.despachado_en)}
          </Dato>
        )}
      </DatosEntrega>
      {error && <Nota tono="error">{error}</Nota>}
      {puedeActuar && (
        <div className="flex justify-end">
          <button type="button" onClick={() => void entregar()} disabled={guardando} className={claseBoton.principal}>
            {guardando ? (
              <LoaderCircle className="size-[18px] animate-spin" strokeWidth={2} aria-hidden="true" />
            ) : (
              <PackageCheck className="size-[18px]" strokeWidth={1.5} aria-hidden="true" />
            )}
            {pedido.estado === "despachado" ? "Marcar entregado" : "Marcar recogido"}
          </button>
        </div>
      )}
    </>
  );
}
