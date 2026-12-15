"use client";

import { useState, type FormEvent } from "react";
import { LoaderCircle } from "lucide-react";

import {
  api,
  ApiError,
  MEDIO_DE_PAGO_LABEL,
  type MedioDePago,
  type PedidoEnLista,
} from "@/lib/api";
import { formatearPesos } from "@/lib/formato";
import { cn } from "@/lib/utils";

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

type Errores = Record<string, string>;

const RED = "No pudimos guardar. Revisa tu conexión e inténtalo de nuevo.";
const MEDIOS = Object.entries(MEDIO_DE_PAGO_LABEL).map(([valor, texto]) => ({
  valor: valor as MedioDePago,
  texto,
}));

/** El pedido de contado espera que la Dueña confirme su pago (HU09 E1). */
export function esperaPagoContado(
  pedido: Pick<PedidoEnLista, "modalidad_pago" | "estado_pago">,
): boolean {
  return (
    pedido.modalidad_pago === "contado" &&
    pedido.estado_pago === "pendiente_de_pago"
  );
}

/** Hoy en Colombia, AAAA-MM-DD, para el campo de fecha. */
function hoyEnColombia(): string {
  return new Intl.DateTimeFormat("en-CA", {
    timeZone: "America/Bogota",
  }).format(new Date());
}

function mensajeDeError(error: unknown): Errores {
  if (error instanceof ApiError && error.status === 422) return error.fields;
  if (error instanceof ApiError && error.status === 409)
    return { form: error.message };
  return { form: RED };
}

/**
 * Panel lateral del pago de contado (HU09): valor exacto, fecha, medio y comprobante si es
 * transferencia (E2, E3, RN04). Las reglas las decide el backend; aquí solo se muestran.
 */
export function PanelPagoContado({
  pedido,
  onCerrar,
  onGuardado,
}: {
  pedido: PedidoEnLista | null;
  onCerrar: () => void;
  onGuardado: (aviso: string) => void;
}) {
  return (
    <PanelLateral
      abierto={pedido !== null}
      sobretitulo={
        pedido ? `Pedido #${pedido.id} · ${pedido.cliente.nombre}` : undefined
      }
      titulo="Pago de contado"
      onCerrar={onCerrar}
      pie={
        <div className="flex justify-end gap-2">
          <button
            type="button"
            onClick={onCerrar}
            className={claseBoton.secundario}
          >
            Cancelar
          </button>
          <button
            type="submit"
            form="form-pago-contado"
            className={claseBoton.principal}
          >
            Registrar pago
          </button>
        </div>
      }
    >
      {pedido && (
        <FormPago key={pedido.id} pedido={pedido} onGuardado={onGuardado} />
      )}
    </PanelLateral>
  );
}

function FormPago({
  pedido,
  onGuardado,
}: {
  pedido: PedidoEnLista;
  onGuardado: (aviso: string) => void;
}) {
  const hoy = hoyEnColombia();
  const aPagar = pedido.valor_pago_contado ?? pedido.total;
  const [valor, setValor] = useState<number | null>(aPagar);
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
      const { pedido: pagado, pago } = await api.registrarPagoContado(
        pedido.id,
        {
          valor,
          fecha,
          medio,
          comprobante: esTransferencia ? comprobante : null,
        },
      );
      onGuardado(
        `Pago de ${formatearPesos(pago.valor)} registrado. El pedido #${pagado.id} queda «Pagado».`,
      );
    } catch (error) {
      setErrores(mensajeDeError(error));
      setGuardando(false);
    }
  }

  return (
    <form
      id="form-pago-contado"
      noValidate
      onSubmit={guardar}
      className="space-y-5"
    >
      {errores.form && <Nota tono="error">{errores.form}</Nota>}
      <dl className="grid grid-cols-2 gap-x-4 gap-y-2 rounded-lg bg-muted px-4 py-3 text-sm">
        <dt className="text-muted-foreground">Total del pedido</dt>
        <dd className="text-right font-medium tabular-nums">
          {formatearPesos(pedido.total)}
        </dd>
        {aPagar !== pedido.total && (
          <>
            <dt className="text-muted-foreground">Envío a cargo del cliente</dt>
            <dd className="text-right font-medium tabular-nums">
              {formatearPesos(aPagar - pedido.total)}
            </dd>
          </>
        )}
        <dt className="text-muted-foreground">Valor a pagar</dt>
        <dd className="text-right font-semibold tabular-nums">
          {formatearPesos(aPagar)}
        </dd>
      </dl>

      <Campo
        id="contado-valor"
        etiqueta="Valor pagado"
        obligatorio
        error={errores.valor}
        ayuda="El pago de contado es uno solo, por el valor exacto del pedido."
      >
        <CampoMonto
          id="contado-valor"
          valor={valor}
          onCambio={(v) => {
            setValor(v);
            setErrores((e) => ({ ...e, valor: "" }));
          }}
          error={errores.valor}
        />
      </Campo>

      <Campo
        id="contado-fecha"
        etiqueta="Fecha del pago"
        obligatorio
        error={errores.fecha}
      >
        <input
          {...propsError("contado-fecha", errores.fecha)}
          type="date"
          value={fecha}
          max={hoy}
          onChange={(e) => {
            setFecha(e.target.value);
            setErrores((x) => ({ ...x, fecha: "" }));
          }}
          className={cn(
            claseCampo,
            "tabular-nums",
            errores.fecha && claseCampoError,
          )}
        />
      </Campo>

      <ControlSegmentado<MedioDePago>
        nombre="medio-contado"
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
          id="contado-comprobante"
          etiqueta="Número de comprobante"
          obligatorio
          error={errores.comprobante}
        >
          <input
            {...propsError("contado-comprobante", errores.comprobante)}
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
        El pedido queda «Pagado» solo cuando registras el pago: el sistema nunca
        lo da por pagado antes de recibir el dinero.
      </Nota>
      {guardando && (
        <p
          className="flex items-center gap-2 text-sm text-muted-foreground"
          aria-live="polite"
        >
          <LoaderCircle
            className="size-4 animate-spin"
            strokeWidth={2}
            aria-hidden="true"
          />
          Guardando…
        </p>
      )}
    </form>
  );
}
