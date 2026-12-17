"use client";

import { useCallback, useEffect, useState } from "react";
import Link from "next/link";
import {
  CircleAlert,
  CircleCheck,
  MessageCircle,
  RotateCw,
  Send,
} from "lucide-react";

import {
  api,
  ApiError,
  type ClienteOmitido,
  type Envio,
  type ResultadoQuincena,
  type ResumenEnvios,
} from "@/lib/api";
import {
  formatearFechaConAnio,
  formatearFechaHora,
  formatearPesos,
  formatearTelefono,
} from "@/lib/formato";
import { cn } from "@/lib/utils";

import { BadgeEntrega } from "../estado-pedido";
import { claseBoton, Nota } from "../formulario";

type Carga =
  | { tipo: "cargando" }
  | { tipo: "listo"; resumen: ResumenEnvios }
  | { tipo: "error" };

const plural = (n: number, uno: string, varios: string) =>
  n === 1 ? uno : varios;
const TIPO: Record<Envio["tipo"], string> = {
  quincenal: "Quincena",
  individual: "Un cliente",
};

/**
 * Envíos WhatsApp (HU12): el envío del estado de cuenta de la quincena a los clientes con saldo
 * (E1, E4), quién no acepta WhatsApp y el historial con lo que avisa Meta (E3).
 */
export function EnviosWhatsApp() {
  const [carga, setCarga] = useState<Carga>({ tipo: "cargando" });
  const [confirmando, setConfirmando] = useState(false);
  const [enviando, setEnviando] = useState(false);
  const [resultado, setResultado] = useState<ResultadoQuincena | null>(null);
  const [error, setError] = useState<string | null>(null);

  const cargar = useCallback(async (signal?: AbortSignal) => {
    try {
      setCarga({
        tipo: "listo",
        resumen: await api.envios({ signal, cache: "no-store" }),
      });
    } catch {
      if (!signal?.aborted) setCarga({ tipo: "error" });
    }
  }, []);

  useEffect(() => {
    const control = new AbortController();
    // eslint-disable-next-line react-hooks/set-state-in-effect -- carga desde la API
    void cargar(control.signal);
    return () => control.abort();
  }, [cargar]);

  async function enviar() {
    if (enviando) return;
    setEnviando(true);
    setError(null);
    try {
      setResultado(await api.enviarQuincena());
      setConfirmando(false);
      await cargar();
    } catch (e) {
      setError(
        e instanceof ApiError
          ? e.message
          : "No pudimos enviar. Revisa tu conexión e inténtalo de nuevo.",
      );
    } finally {
      setEnviando(false);
    }
  }

  return (
    <>
      <div>
        <p className="text-xs font-medium uppercase tracking-wide text-muted-foreground">
          Envíos WhatsApp
        </p>
        <h1 className="mt-2 text-balance font-serif text-[30px] font-semibold leading-tight">
          Estados de cuenta por WhatsApp
        </h1>
        <p className="mt-2 text-sm text-muted-foreground">
          Se cobra el 15 y el último día de cada mes. Solo reciben los clientes
          con saldo que aceptan WhatsApp.
        </p>
      </div>

      {carga.tipo === "cargando" && (
        <div className="mt-8 space-y-3" aria-label="Cargando envíos">
          {Array.from({ length: 3 }, (_, i) => (
            <div key={i} className="h-20 animate-pulse rounded-xl bg-muted" />
          ))}
        </div>
      )}

      {carga.tipo === "error" && (
        <div
          role="alert"
          className="mt-8 flex flex-wrap items-center justify-between gap-3 rounded-xl bg-card p-5 shadow-card"
        >
          <p className="flex items-center gap-2 text-sm">
            <CircleAlert
              className="size-5 text-estado-error-foreground"
              strokeWidth={1.5}
              aria-hidden="true"
            />
            No pudimos cargar los envíos.
          </p>
          <button
            type="button"
            onClick={() => void cargar()}
            className={claseBoton.secundario}
          >
            <RotateCw
              className="size-[18px]"
              strokeWidth={1.5}
              aria-hidden="true"
            />
            Reintentar
          </button>
        </div>
      )}

      {carga.tipo === "listo" && (
        <div className="mt-8 space-y-6">
          {carga.resumen.modo_prueba && (
            <Nota tono="advertencia">
              Modo de prueba: WhatsApp aún no está conectado. Los envíos quedan
              registrados como prueba y a los clientes no les llega nada.
            </Nota>
          )}

          <section
            aria-labelledby="titulo-quincena"
            className="rounded-xl bg-card p-5 shadow-card"
          >
            <h2
              id="titulo-quincena"
              className="font-serif text-xl font-semibold"
            >
              Quincena del{" "}
              {formatearFechaConAnio(
                `${carga.resumen.dia_de_cobro}T12:00:00-05:00`,
              )}
            </h2>
            <EstadoQuincena resumen={carga.resumen} />

            {error && (
              <div className="mt-4">
                <Nota tono="error">{error}</Nota>
              </div>
            )}

            {carga.resumen.por_enviar > 0 && !confirmando && (
              <button
                type="button"
                onClick={() => setConfirmando(true)}
                className={cn(claseBoton.principal, "mt-4")}
              >
                <Send
                  className="size-[18px]"
                  strokeWidth={1.5}
                  aria-hidden="true"
                />
                Enviar estados de cuenta
              </button>
            )}
            {confirmando && (
              <div className="mt-4 space-y-3 rounded-lg bg-muted p-4">
                <p className="text-pretty text-sm">
                  Se enviará el estado de cuenta en PDF a{" "}
                  <span className="font-medium tabular-nums">
                    {carga.resumen.por_enviar}
                  </span>{" "}
                  {plural(carga.resumen.por_enviar, "cliente", "clientes")}
                  {carga.resumen.modo_prueba
                    ? " (en modo de prueba no les llega nada)."
                    : "."}
                </p>
                <div className="flex flex-wrap gap-2">
                  <button
                    type="button"
                    onClick={() => void enviar()}
                    disabled={enviando}
                    className={claseBoton.principal}
                  >
                    {enviando ? "Enviando…" : "Sí, enviar"}
                  </button>
                  <button
                    type="button"
                    onClick={() => setConfirmando(false)}
                    disabled={enviando}
                    className={claseBoton.secundario}
                  >
                    Cancelar
                  </button>
                </div>
              </div>
            )}
            {resultado && <Resultado resultado={resultado} />}
          </section>

          {carga.resumen.no_aceptan.length > 0 && (
            <NoAceptan clientes={carga.resumen.no_aceptan} />
          )}

          <Historial envios={carga.resumen.envios} />
        </div>
      )}
    </>
  );
}

function EstadoQuincena({ resumen }: { resumen: ResumenEnvios }) {
  if (resumen.por_enviar > 0) {
    return (
      <p className="mt-2 text-sm text-muted-foreground">
        <span className="font-medium tabular-nums text-foreground">
          {resumen.por_enviar}
        </span>{" "}
        {plural(
          resumen.por_enviar,
          "cliente con saldo aún no recibe",
          "clientes con saldo aún no reciben",
        )}{" "}
        el estado de cuenta de esta quincena.
      </p>
    );
  }
  return (
    <p className="mt-2 flex items-start gap-2 text-sm text-muted-foreground">
      <CircleCheck
        className="mt-0.5 size-4 shrink-0 text-primary"
        strokeWidth={2}
        aria-hidden="true"
      />
      {resumen.ultimo_envio_quincenal
        ? `Envío hecho el ${formatearFechaHora(resumen.ultimo_envio_quincenal)}; no queda nadie por enviar.`
        : "No hay clientes con saldo que acepten WhatsApp."}
    </p>
  );
}

function Resultado({ resultado }: { resultado: ResultadoQuincena }) {
  const enviados = resultado.enviados.length;
  return (
    <div className="mt-4 space-y-2">
      <Nota>
        {enviados > 0
          ? `${resultado.modo_prueba ? "Registrados en prueba" : "Enviados"}: ${enviados} ${plural(enviados, "estado de cuenta", "estados de cuenta")}.`
          : "No se envió ningún estado de cuenta nuevo."}
      </Nota>
      {resultado.fallidos.length > 0 && (
        <Nota tono="error">
          No se pudo enviar a{" "}
          {resultado.fallidos
            .map(
              (f) => `${f.cliente.nombre} (${f.error ?? "error de WhatsApp"})`,
            )
            .join("; ")}
          . Vuelve a enviar para reintentar solo a quienes fallaron.
        </Nota>
      )}
    </div>
  );
}

function NoAceptan({ clientes }: { clientes: ClienteOmitido[] }) {
  return (
    <section
      aria-labelledby="titulo-no-aceptan"
      className="rounded-xl bg-card shadow-card"
    >
      <div className="p-5">
        <h2 id="titulo-no-aceptan" className="font-serif text-xl font-semibold">
          Con saldo, sin WhatsApp
        </h2>
        <p className="mt-1 text-pretty text-sm text-muted-foreground">
          No aceptan mensajes por WhatsApp: no se les envía nada. Si un cliente
          ya aceptó, márcalo en sus datos en{" "}
          <Link
            href="/clientes"
            className="font-medium text-foreground underline underline-offset-2"
          >
            Clientes
          </Link>
          .
        </p>
      </div>
      <ul className="divide-y divide-border-soft border-t border-border-soft">
        {clientes.map((c) => (
          <li
            key={c.cliente.id}
            className="flex items-center justify-between gap-3 px-5 py-3 text-sm"
          >
            <div className="min-w-0">
              <p className="break-words font-medium">{c.cliente.nombre}</p>
              <p className="text-xs tabular-nums text-muted-foreground">
                {formatearTelefono(c.cliente.telefono)}
              </p>
            </div>
            <p className="shrink-0 font-medium tabular-nums">
              {formatearPesos(c.saldo)}
            </p>
          </li>
        ))}
      </ul>
    </section>
  );
}

function Historial({ envios }: { envios: Envio[] }) {
  return (
    <section
      aria-labelledby="titulo-historial"
      className="rounded-xl bg-card shadow-card"
    >
      <h2
        id="titulo-historial"
        className="p-5 font-serif text-xl font-semibold"
      >
        Historial de envíos
      </h2>
      {envios.length === 0 ? (
        <div className="flex flex-col items-center border-t border-border-soft px-5 py-12 text-center">
          <MessageCircle
            className="size-8 text-muted-foreground"
            strokeWidth={1.5}
            aria-hidden="true"
          />
          <p className="mt-3 font-serif text-xl font-semibold">
            Aún no hay envíos
          </p>
          <p className="mt-1 max-w-sm text-pretty text-sm text-muted-foreground">
            Aquí verás cada estado de cuenta enviado, con su fecha y si el
            cliente lo recibió o lo leyó.
          </p>
        </div>
      ) : (
        <>
          <ul className="divide-y divide-border-soft border-t border-border-soft md:hidden">
            {envios.map((e) => (
              <li key={e.id} className="space-y-1.5 px-4 py-3 text-sm">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <p className="break-words font-medium">{e.cliente.nombre}</p>
                  <BadgeEntrega
                    estado={e.estado_entrega}
                    simulado={e.simulado}
                  />
                </div>
                <p className="text-xs text-muted-foreground">
                  <time dateTime={e.fecha} className="tabular-nums">
                    {formatearFechaHora(e.fecha)}
                  </time>{" "}
                  · {TIPO[e.tipo]} · Saldo{" "}
                  <span className="tabular-nums">
                    {formatearPesos(e.saldo_enviado)}
                  </span>
                </p>
                {e.error && (
                  <p className="break-words text-xs text-estado-error-foreground">
                    {e.error}
                  </p>
                )}
              </li>
            ))}
          </ul>
          <div className="hidden md:block">
            <table className="w-full text-sm">
              <thead>
                <tr className="text-left text-xs text-muted-foreground">
                  <th scope="col" className="px-5 py-3 font-medium">
                    Fecha
                  </th>
                  <th scope="col" className="px-3 py-3 font-medium">
                    Cliente
                  </th>
                  <th scope="col" className="px-3 py-3 font-medium">
                    Envío
                  </th>
                  <th scope="col" className="px-3 py-3 text-right font-medium">
                    Saldo enviado
                  </th>
                  <th scope="col" className="px-5 py-3 font-medium">
                    Estado
                  </th>
                </tr>
              </thead>
              <tbody className="divide-y divide-border-soft border-t border-border-soft">
                {envios.map((e) => (
                  <tr key={e.id}>
                    <td className="whitespace-nowrap px-5 py-3 tabular-nums text-muted-foreground">
                      <time dateTime={e.fecha}>
                        {formatearFechaHora(e.fecha)}
                      </time>
                    </td>
                    <td className="px-3 py-3">
                      <p className="font-medium">{e.cliente.nombre}</p>
                      <p className="whitespace-nowrap text-xs tabular-nums text-muted-foreground">
                        {formatearTelefono(e.cliente.telefono)}
                      </p>
                    </td>
                    <td className="px-3 py-3">{TIPO[e.tipo]}</td>
                    <td className="px-3 py-3 text-right font-medium tabular-nums">
                      {formatearPesos(e.saldo_enviado)}
                    </td>
                    <td className="px-5 py-3">
                      <BadgeEntrega
                        estado={e.estado_entrega}
                        simulado={e.simulado}
                      />
                      {e.error && (
                        <p className="mt-1.5 break-words text-xs text-estado-error-foreground">
                          {e.error}
                        </p>
                      )}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </>
      )}
    </section>
  );
}
