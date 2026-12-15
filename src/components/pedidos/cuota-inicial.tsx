"use client";

import { useState, type FormEvent } from "react";
import { LoaderCircle } from "lucide-react";

import {
  api,
  ApiError,
  MEDIO_DE_PAGO_LABEL,
  type MedioDePago,
  type Pedido,
  type PedidoEnLista,
} from "@/lib/api";
import { formatearPesos } from "@/lib/formato";
import { cn } from "@/lib/utils";

import { nombreEstado } from "../estado-pedido";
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
import { PanelLateral } from "../panel-lateral";

/** Qué se hace con la cuota del pedido: fijarla (o corregirla) o registrar su pago (HU04). */
export type AccionCuota = "fijar" | "pagar";

/** La acción que le toca a un pedido según su estado, o null si no tiene nada pendiente. */
export function accionCuota(pedido: Pick<PedidoEnLista, "estado">): AccionCuota | null {
  if (pedido.estado === "cuota_inicial_por_fijar") return "fijar";
  if (pedido.estado === "esperando_cuota_inicial") return "pagar";
  return null;
}

type Errores = Record<string, string>;

const RED = "No pudimos guardar. Revisa tu conexión e inténtalo de nuevo.";
const MEDIOS = Object.entries(MEDIO_DE_PAGO_LABEL).map(([valor, texto]) => ({
  valor: valor as MedioDePago,
  texto,
}));

/** Hoy en Colombia, AAAA-MM-DD, para el campo de fecha. */
function hoyEnColombia(): string {
  return new Intl.DateTimeFormat("en-CA", { timeZone: "America/Bogota" }).format(new Date());
}

function mensajeDeError(error: unknown): Errores {
  if (error instanceof ApiError && error.status === 422) return error.fields;
  if (error instanceof ApiError && error.status === 409) return { form: error.message };
  return { form: RED };
}

/**
 * Panel lateral de la cuota inicial (HU04): fijarla o corregirla (E1, E2) y registrar su pago
 * único por el valor completo, con fecha, medio y comprobante si es transferencia (E3 a E5).
 * Las reglas las decide el backend; aquí solo se muestran sus mensajes.
 */
export function PanelCuotaInicial({
  pedido,
  accion,
  onCambiarAccion,
  onCerrar,
  onGuardado,
}: {
  pedido: PedidoEnLista | null;
  accion: AccionCuota;
  onCambiarAccion: (accion: AccionCuota) => void;
  onCerrar: () => void;
  onGuardado: (aviso: string) => void;
}) {
  return (
    <PanelLateral
      abierto={pedido !== null}
      sobretitulo={pedido ? `Pedido #${pedido.id} · ${pedido.cliente.nombre}` : undefined}
      titulo={accion === "fijar" ? "Cuota inicial" : "Pago de la cuota inicial"}
      onCerrar={onCerrar}
      pie={
        <div className="flex justify-end gap-2">
          <button type="button" onClick={onCerrar} className={claseBoton.secundario}>
            Cancelar
          </button>
          <button
            type="submit"
            form="form-cuota-inicial"
            className={claseBoton.principal}
          >
            {accion === "fijar" ? "Guardar cuota" : "Registrar pago"}
          </button>
        </div>
      }
    >
      {pedido &&
        (accion === "fijar" ? (
          <FijarCuota key={`fijar-${pedido.id}`} pedido={pedido} onGuardado={onGuardado} />
        ) : (
          <PagarCuota
            key={`pagar-${pedido.id}`}
            pedido={pedido}
            onCorregir={() => onCambiarAccion("fijar")}
            onGuardado={onGuardado}
          />
        ))}
    </PanelLateral>
  );
}

function Resumen({ pedido, cuota }: { pedido: PedidoEnLista; cuota: number | null }) {
  return (
    <dl className="grid grid-cols-2 gap-x-4 gap-y-2 rounded-lg bg-muted px-4 py-3 text-sm">
      <dt className="text-muted-foreground">Total del pedido</dt>
      <dd className="text-right font-medium tabular-nums">{formatearPesos(pedido.total)}</dd>
      {cuota !== null && (
        <>
          <dt className="text-muted-foreground">Cuota inicial</dt>
          <dd className="text-right font-medium tabular-nums">{formatearPesos(cuota)}</dd>
          <dt className="text-muted-foreground">Queda por pagar a crédito</dt>
          <dd className="text-right font-medium tabular-nums">
            {formatearPesos(Math.max(pedido.total - cuota, 0))}
          </dd>
        </>
      )}
    </dl>
  );
}

function FijarCuota({
  pedido,
  onGuardado,
}: {
  pedido: PedidoEnLista;
  onGuardado: (aviso: string) => void;
}) {
  const [cuota, setCuota] = useState<number | null>(pedido.cuota_inicial);
  const [errores, setErrores] = useState<Errores>({});
  const [guardando, setGuardando] = useState(false);

  async function guardar(evento: FormEvent) {
    evento.preventDefault();
    if (guardando) return;
    setGuardando(true);
    setErrores({});
    try {
      const guardado: Pedido = await api.fijarCuotaInicial(pedido.id, cuota);
      onGuardado(
        `Cuota inicial de ${formatearPesos(guardado.cuota_inicial ?? 0)} fijada en el pedido #${guardado.id}. Queda en «${nombreEstado(guardado.estado)}».`,
      );
    } catch (error) {
      setErrores(mensajeDeError(error));
      setGuardando(false);
    }
  }

  return (
    <form id="form-cuota-inicial" noValidate onSubmit={guardar} className="space-y-5">
      {errores.form && <Nota tono="error">{errores.form}</Nota>}
      <Resumen pedido={pedido} cuota={cuota} />
      <Campo
        id="cuota-valor"
        etiqueta="Valor de la cuota inicial"
        obligatorio
        error={errores.cuota_inicial}
        ayuda="De $10.000 a $100.000. Se paga en un solo pago por su valor completo."
      >
        <CampoMonto
          id="cuota-valor"
          valor={cuota}
          onCambio={(v) => {
            setCuota(v);
            setErrores((e) => ({ ...e, cuota_inicial: "" }));
          }}
          error={errores.cuota_inicial}
        />
      </Campo>
      {guardando && <Guardando />}
    </form>
  );
}

function PagarCuota({
  pedido,
  onCorregir,
  onGuardado,
}: {
  pedido: PedidoEnLista;
  onCorregir: () => void;
  onGuardado: (aviso: string) => void;
}) {
  const hoy = hoyEnColombia();
  const [valor, setValor] = useState<number | null>(pedido.cuota_inicial);
  const [fecha, setFecha] = useState(hoy);
  const [medio, setMedio] = useState<MedioDePago | null>(null);
  const [comprobante, setComprobante] = useState("");
  const [errores, setErrores] = useState<Errores>({});
  const [guardando, setGuardando] = useState(false);
  const esTransferencia = medio !== null && medio !== "efectivo";

  async function guardar(evento: FormEvent) {
    evento.preventDefault();
    if (guardando) return;
    setGuardando(true);
    setErrores({});
    try {
      const { pedido: abonado, saldo_deuda } = await api.registrarPagoCuota(pedido.id, {
        valor,
        fecha,
        medio,
        comprobante: esTransferencia ? comprobante : null,
      });
      const deuda =
        saldo_deuda > 0
          ? `Nace su deuda por ${formatearPesos(saldo_deuda)}.`
          : "La cuota cubrió todo el pedido: no queda deuda.";
      onGuardado(
        `Pago de la cuota del pedido #${abonado.id} registrado. Queda en «${nombreEstado(abonado.estado)}». ${deuda}`,
      );
    } catch (error) {
      setErrores(mensajeDeError(error));
      setGuardando(false);
    }
  }

  return (
    <form id="form-cuota-inicial" noValidate onSubmit={guardar} className="space-y-5">
      {errores.form && <Nota tono="error">{errores.form}</Nota>}
      <Resumen pedido={pedido} cuota={pedido.cuota_inicial} />
      <div className="flex flex-wrap items-center justify-between gap-2 text-sm">
        <p className="text-muted-foreground">¿La cuota cambió?</p>
        <button type="button" onClick={onCorregir} className={claseBoton.secundario}>
          Corregir cuota
        </button>
      </div>

      <Campo
        id="pago-valor"
        etiqueta="Valor pagado"
        obligatorio
        error={errores.valor}
        ayuda="La cuota inicial se paga en un solo pago por su valor completo."
      >
        <CampoMonto
          id="pago-valor"
          valor={valor}
          onCambio={(v) => {
            setValor(v);
            setErrores((e) => ({ ...e, valor: "" }));
          }}
          error={errores.valor}
        />
      </Campo>

      <Campo id="pago-fecha" etiqueta="Fecha del pago" obligatorio error={errores.fecha}>
        <input
          {...propsError("pago-fecha", errores.fecha)}
          type="date"
          value={fecha}
          max={hoy}
          onChange={(e) => {
            setFecha(e.target.value);
            setErrores((x) => ({ ...x, fecha: "" }));
          }}
          className={cn(claseCampo, "tabular-nums", errores.fecha && claseCampoError)}
        />
      </Campo>

      <ControlSegmentado<MedioDePago>
        nombre="medio"
        etiqueta="Medio de pago"
        opciones={MEDIOS}
        valor={medio}
        onCambio={(v) => {
          setMedio(v);
          setErrores((e) => ({ ...e, medio: "", comprobante: "" }));
        }}
        error={errores.medio}
      />

      {esTransferencia && (
        <Campo
          id="pago-comprobante"
          etiqueta="Número de comprobante"
          obligatorio
          error={errores.comprobante}
        >
          <input
            {...propsError("pago-comprobante", errores.comprobante)}
            inputMode="numeric"
            autoComplete="off"
            value={comprobante}
            onChange={(e) => {
              setComprobante(e.target.value);
              setErrores((x) => ({ ...x, comprobante: "" }));
            }}
            className={cn(claseCampo, errores.comprobante && claseCampoError)}
          />
        </Campo>
      )}

      <Nota>
        Al registrar el pago, el pedido pasa a «{nombreEstado("cuota_inicial_abonada")}» y nace su
        deuda por lo que queda.
      </Nota>
      {guardando && <Guardando />}
    </form>
  );
}

function Guardando() {
  return (
    <p className="flex items-center gap-2 text-sm text-muted-foreground" aria-live="polite">
      <LoaderCircle className="size-4 animate-spin" strokeWidth={2} aria-hidden="true" />
      Guardando…
    </p>
  );
}
