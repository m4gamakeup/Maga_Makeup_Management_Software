"use client";

import { useState, type FormEvent } from "react";
import { LoaderCircle } from "lucide-react";

import { api, ApiError, type AbonoRegistrado, type Id, type MedioPago } from "@/lib/api";
import { formatearFechaConAnio, formatearPesos } from "@/lib/formato";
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

/** Una deuda abierta con saldo, a la que se le puede abonar. */
export type DeudaAbonable = {
  deuda_id: Id;
  pedido_id: Id;
  fecha: string;
  saldo: number;
};

type Errores = Partial<Record<"valor" | "medio" | "comprobante" | "form", string>>;

/** Mismos textos que backend/reglas/cartera.py; la API decide (RN04, RN05). */
const MEDIOS: { valor: MedioPago; texto: string }[] = [
  { valor: "efectivo", texto: "Efectivo" },
  { valor: "transferencia_bancolombia", texto: "Bancolombia" },
  { valor: "transferencia_nequi", texto: "Nequi" },
];

const MENSAJES = {
  valor: "El abono debe ser mayor a $0.",
  mayor: (saldo: number) =>
    `El abono no puede ser mayor que el saldo pendiente (${formatearPesos(saldo)}).`,
  medio: "Elige el medio de pago: efectivo o transferencia.",
  comprobante: "Escribe el número de comprobante de la transferencia.",
  red: "No pudimos registrar el abono. Revisa tu conexión e inténtalo de nuevo.",
};

/**
 * Registrar un abono a una deuda (HU14). Cada abono va contra una deuda; si el cliente tiene
 * varias, se sugiere la más antigua. Lo que valida aquí es una ayuda: la API decide.
 */
export function RegistrarAbono({
  deudas,
  deudaInicial,
  onRegistrado,
  onCancelar,
}: {
  deudas: DeudaAbonable[];
  deudaInicial?: Id;
  onRegistrado: (resultado: AbonoRegistrado) => void;
  onCancelar: () => void;
}) {
  const [deudaId, setDeudaId] = useState<Id>(deudaInicial ?? deudas[0].deuda_id);
  const [valor, setValor] = useState<number | null>(null);
  const [medio, setMedio] = useState<MedioPago | null>(null);
  const [comprobante, setComprobante] = useState("");
  const [errores, setErrores] = useState<Errores>({});
  const [guardando, setGuardando] = useState(false);

  const deuda = deudas.find((d) => d.deuda_id === deudaId) ?? deudas[0];
  const esTransferencia = medio !== null && medio !== "efectivo";
  const saldoDespues = valor !== null && valor > 0 && valor <= deuda.saldo ? deuda.saldo - valor : null;

  async function guardar(evento: FormEvent<HTMLFormElement>) {
    evento.preventDefault();
    const nuevos: Errores = {};
    if (!valor || valor <= 0) nuevos.valor = MENSAJES.valor;
    else if (valor > deuda.saldo) nuevos.valor = MENSAJES.mayor(deuda.saldo);
    if (!medio) nuevos.medio = MENSAJES.medio;
    if (esTransferencia && !comprobante.trim()) nuevos.comprobante = MENSAJES.comprobante;
    setErrores(nuevos);
    if (Object.keys(nuevos).length > 0) return;

    setGuardando(true);
    try {
      onRegistrado(
        await api.registrarAbono(deuda.deuda_id, {
          valor,
          medio,
          comprobante: esTransferencia ? comprobante.trim() : null,
        }),
      );
    } catch (error) {
      if (error instanceof ApiError && error.status === 422) setErrores(error.fields);
      else if (error instanceof ApiError && (error.status === 409 || error.status === 404))
        setErrores({ form: error.message });
      else setErrores({ form: MENSAJES.red });
      setGuardando(false);
    }
  }

  return (
    <form noValidate onSubmit={guardar} className="space-y-5">
      {errores.form && <Nota tono="error">{errores.form}</Nota>}

      {deudas.length > 1 ? (
        <fieldset>
          <legend className="mb-1.5 text-[12.5px] font-medium">
            ¿A qué compra abona? <span className="font-normal text-muted-foreground">(la más antigua primero)</span>
          </legend>
          <div className="space-y-2">
            {deudas.map((opcion) => (
              <label
                key={opcion.deuda_id}
                className={cn(
                  "flex cursor-pointer items-center justify-between gap-3 rounded-lg border px-3 py-2.5 text-sm transition-colors duration-150 has-[:focus-visible]:outline has-[:focus-visible]:outline-2 has-[:focus-visible]:outline-ring",
                  opcion.deuda_id === deuda.deuda_id
                    ? "border-primary bg-estado-marca"
                    : "border-border hover:bg-muted",
                )}
              >
                <input
                  type="radio"
                  name="abono-deuda"
                  value={String(opcion.deuda_id)}
                  checked={opcion.deuda_id === deuda.deuda_id}
                  onChange={() => {
                    setDeudaId(opcion.deuda_id);
                    setErrores((x) => ({ ...x, valor: undefined, form: undefined }));
                  }}
                  className="sr-only"
                />
                <span className="min-w-0">
                  <span className="block font-medium tabular-nums">Pedido #{opcion.pedido_id}</span>
                  <span className="block text-xs text-muted-foreground tabular-nums">
                    {formatearFechaConAnio(opcion.fecha)}
                  </span>
                </span>
                <span className="shrink-0 text-right">
                  <span className="block text-xs text-muted-foreground">Saldo</span>
                  <span className="block font-medium tabular-nums">{formatearPesos(opcion.saldo)}</span>
                </span>
              </label>
            ))}
          </div>
        </fieldset>
      ) : (
        <div className="rounded-lg bg-muted px-4 py-3 text-sm">
          <p className="font-medium tabular-nums">Pedido #{deuda.pedido_id}</p>
          <p className="mt-0.5 text-muted-foreground">
            Saldo pendiente{" "}
            <span className="font-medium tabular-nums text-foreground">{formatearPesos(deuda.saldo)}</span>
          </p>
        </div>
      )}

      <Campo id="abono-valor" etiqueta="Valor del abono" obligatorio error={errores.valor}>
        <CampoMonto
          id="abono-valor"
          valor={valor}
          onCambio={(nuevo) => {
            setValor(nuevo);
            setErrores((x) => ({ ...x, valor: undefined }));
          }}
          error={errores.valor}
        />
      </Campo>
      <div className="-mt-3 flex flex-wrap items-center justify-between gap-2 text-[12.5px] text-muted-foreground">
        <button
          type="button"
          onClick={() => {
            setValor(deuda.saldo);
            setErrores((x) => ({ ...x, valor: undefined }));
          }}
          className="font-medium text-primary underline-offset-2 hover:underline"
        >
          Abonar todo el saldo ({formatearPesos(deuda.saldo)})
        </button>
        {saldoDespues !== null && (
          <span>
            {saldoDespues === 0 ? (
              "La deuda queda saldada y se cierra sola."
            ) : (
              <>
                Saldo después:{" "}
                <span className="font-medium tabular-nums text-foreground">
                  {formatearPesos(saldoDespues)}
                </span>
              </>
            )}
          </span>
        )}
      </div>

      <ControlSegmentado
        nombre="abono-medio"
        etiqueta="Medio de pago"
        opciones={MEDIOS}
        valor={medio}
        onCambio={(nuevo) => {
          setMedio(nuevo);
          setErrores((x) => ({ ...x, medio: undefined, comprobante: undefined }));
        }}
        error={errores.medio}
      />

      {esTransferencia && (
        <Campo
          id="abono-comprobante"
          etiqueta="Número de comprobante"
          obligatorio
          error={errores.comprobante}
        >
          <input
            {...propsError("abono-comprobante", errores.comprobante)}
            autoComplete="off"
            maxLength={60}
            value={comprobante}
            onChange={(e) => {
              setComprobante(e.target.value);
              setErrores((x) => ({ ...x, comprobante: undefined }));
            }}
            className={cn(claseCampo, errores.comprobante && claseCampoError)}
          />
        </Campo>
      )}

      <div className="flex flex-col-reverse gap-2 pt-2 sm:flex-row sm:justify-end">
        <button type="button" onClick={onCancelar} className={claseBoton.secundario}>
          Cancelar
        </button>
        <button type="submit" disabled={guardando} className={claseBoton.principal}>
          {guardando && (
            <LoaderCircle className="size-[18px] animate-spin" strokeWidth={2} aria-hidden="true" />
          )}
          {guardando ? "Registrando…" : "Registrar abono"}
        </button>
      </div>
    </form>
  );
}
