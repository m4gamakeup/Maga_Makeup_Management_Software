"use client";

import { useCallback, useEffect, useState, type ReactNode } from "react";
import Link from "next/link";
import { CircleAlert, Copy, PlugZap, RotateCw } from "lucide-react";

import {
  api,
  ApiError,
  type EstadoWhatsApp,
  type PlantillaWhatsApp,
} from "@/lib/api";
import { formatearFechaHora } from "@/lib/formato";
import { cn } from "@/lib/utils";

import { claseBoton, Nota, Toast } from "../formulario";
import { useCurrentUser } from "../session-panel";

type Pestana = "cloud_api" | "plantillas";
type Carga =
  | { tipo: "cargando" }
  | { tipo: "listo"; estado: EstadoWhatsApp; plantillas: PlantillaWhatsApp[] }
  | { tipo: "error" };

const PESTANAS: { valor: Pestana; texto: string }[] = [
  { valor: "cloud_api", texto: "Cloud API" },
  { valor: "plantillas", texto: "Plantillas" },
];

/**
 * Configuración (solo Administrador, docs/diseno.md): la conexión con la Cloud API de Meta y las
 * plantillas de WhatsApp (HU12, ADR 0002). Los secretos nunca se muestran ni se editan aquí: se
 * cambian en las variables de entorno de Vercel.
 */
export function Configuracion() {
  const usuario = useCurrentUser();
  if (usuario && usuario.role !== "admin") {
    return (
      <div className="rounded-xl bg-card p-8 text-center shadow-card">
        <p className="font-serif text-xl font-semibold">
          Esta sección es solo para el Administrador
        </p>
        <Link href="/" className={cn(claseBoton.secundario, "mt-5")}>
          Ir al Inicio
        </Link>
      </div>
    );
  }
  return <PanelConfiguracion />;
}

function PanelConfiguracion() {
  const [pestana, setPestana] = useState<Pestana>("cloud_api");
  const [carga, setCarga] = useState<Carga>({ tipo: "cargando" });
  const [aviso, setAviso] = useState<string | null>(null);
  const [errorPrueba, setErrorPrueba] = useState<string | null>(null);
  const [probando, setProbando] = useState(false);

  const cargar = useCallback(async (signal?: AbortSignal) => {
    try {
      const [estado, plantillas] = await Promise.all([
        api.estadoWhatsApp({ signal, cache: "no-store" }),
        api.plantillasWhatsApp({ signal }),
      ]);
      setCarga({ tipo: "listo", estado, plantillas });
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

  async function probar() {
    setProbando(true);
    setErrorPrueba(null);
    try {
      const { numero } = await api.probarWhatsApp();
      setAviso(
        `Conexión con Meta correcta${numero ? `: número ${numero}` : ""}.`,
      );
    } catch (e) {
      setErrorPrueba(
        e instanceof ApiError
          ? e.message
          : "No pudimos conectar. Inténtalo de nuevo.",
      );
    } finally {
      setProbando(false);
    }
  }

  return (
    <>
      <p className="text-xs font-medium uppercase tracking-wide text-muted-foreground">
        Configuración
      </p>
      <h1 className="mt-2 text-balance font-serif text-[30px] font-semibold leading-tight">
        WhatsApp
      </h1>

      <div
        role="tablist"
        aria-label="Configuración"
        className="mt-6 grid grid-cols-2 gap-1 rounded-lg bg-muted p-1 sm:max-w-sm"
      >
        {PESTANAS.map(({ valor, texto }) => (
          <button
            key={valor}
            type="button"
            role="tab"
            aria-selected={pestana === valor}
            onClick={() => setPestana(valor)}
            className={cn(
              "h-10 rounded-md text-sm font-medium transition-colors duration-150",
              pestana === valor
                ? "bg-card text-foreground shadow-card"
                : "text-muted-foreground hover:text-foreground",
            )}
          >
            {texto}
          </button>
        ))}
      </div>

      {carga.tipo === "cargando" && (
        <div
          className="mt-6 h-64 animate-pulse rounded-xl bg-muted"
          aria-label="Cargando"
        />
      )}
      {carga.tipo === "error" && (
        <div
          role="alert"
          className="mt-6 flex flex-wrap items-center justify-between gap-3 rounded-xl bg-card p-5 shadow-card"
        >
          <p className="flex items-center gap-2 text-sm">
            <CircleAlert
              className="size-5 text-estado-error-foreground"
              strokeWidth={1.5}
              aria-hidden="true"
            />
            No pudimos cargar la configuración.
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

      {carga.tipo === "listo" && pestana === "cloud_api" && (
        <section className="mt-6 space-y-5 rounded-xl bg-card p-5 shadow-card">
          {carga.estado.modo_prueba && (
            <Nota tono="advertencia">
              Modo de prueba: los envíos se registran pero no salen hacia Meta
              ni llegan a los clientes.{" "}
              {carga.estado.configurado
                ? "Se activó con WHATSAPP_TEST_MODE."
                : "Falta configurar el token y el número en Vercel."}
            </Nota>
          )}
          <dl className="grid gap-x-6 gap-y-3 text-sm sm:grid-cols-2">
            <Dato titulo="ID del número">
              {carga.estado.phone_number_id || "Sin configurar"}
            </Dato>
            <Dato titulo="ID de la cuenta de WhatsApp Business">
              {carga.estado.business_account_id || "Sin configurar"}
            </Dato>
            <Dato titulo="Versión de la Graph API">
              {carga.estado.api_version}
            </Dato>
            <Dato titulo="Webhook">
              <span className="flex flex-wrap items-center gap-2">
                <code className="break-all font-mono text-[13px]">
                  {carga.estado.webhook_ruta}
                </code>
                <button
                  type="button"
                  onClick={() =>
                    void navigator.clipboard
                      ?.writeText(
                        `${window.location.origin}${carga.estado.webhook_ruta}`,
                      )
                      .then(() => setAviso("Ruta del webhook copiada."))
                  }
                  className={cn(claseBoton.secundario, "h-8 px-2 text-[13px]")}
                >
                  <Copy
                    className="size-3.5"
                    strokeWidth={1.5}
                    aria-hidden="true"
                  />
                  Copiar
                </button>
              </span>
            </Dato>
            <Dato titulo="Token de acceso">
              <Secreto listo={carga.estado.token_configurado} />
            </Dato>
            <Dato titulo="Secreto de la app (firma del webhook)">
              <Secreto listo={carga.estado.app_secret_configurado} />
            </Dato>
            <Dato titulo="Token de verificación del webhook">
              <Secreto listo={carga.estado.verify_token_configurado} />
            </Dato>
            <Dato titulo="Último aviso de Meta">
              {carga.estado.ultimo_evento_webhook
                ? formatearFechaHora(carga.estado.ultimo_evento_webhook)
                : "Ninguno todavía"}
            </Dato>
            <Dato titulo="Envíos fallidos (15 días)">
              <Link
                href="/envios"
                className="tabular-nums underline underline-offset-2"
              >
                {carga.estado.envios_fallidos_15_dias}
              </Link>
            </Dato>
          </dl>
          <p className="text-pretty text-[13px] text-muted-foreground">
            Los secretos se cambian en las variables de entorno de Vercel
            (WHATSAPP_ACCESS_TOKEN, WHATSAPP_APP_SECRET, WHATSAPP_VERIFY_TOKEN);
            nunca se muestran aquí.
          </p>
          {errorPrueba && <Nota tono="error">{errorPrueba}</Nota>}
          <button
            type="button"
            onClick={() => void probar()}
            disabled={probando}
            className={claseBoton.principal}
          >
            <PlugZap
              className="size-[18px]"
              strokeWidth={1.5}
              aria-hidden="true"
            />
            {probando ? "Probando…" : "Probar conexión"}
          </button>
        </section>
      )}

      {carga.tipo === "listo" && pestana === "plantillas" && (
        <section className="mt-6 space-y-4">
          <Nota>
            Las plantillas se crean en Meta con el script del repositorio y Meta
            las aprueba como utilidad. Aquí se ve el texto exacto y qué dato va
            en cada variable.
          </Nota>
          {carga.plantillas.map((p) => (
            <article
              key={p.nombre}
              className="rounded-xl bg-card p-5 shadow-card"
            >
              <h2 className="break-all font-mono text-sm font-semibold">
                {p.nombre}
              </h2>
              <p className="mt-1 text-sm text-muted-foreground">{p.cuando}</p>
              <p className="mt-1 text-xs text-muted-foreground">
                Utilidad · español ·{" "}
                {p.encabezado_documento
                  ? "PDF del estado de cuenta adjunto"
                  : "sin adjunto"}
              </p>
              <div className="mt-4 rounded-lg bg-muted p-4 text-sm">
                <p className="whitespace-pre-wrap text-pretty">
                  {p.vista_previa}
                </p>
                <p className="mt-2 text-xs text-muted-foreground">{p.pie}</p>
              </div>
              <ul className="mt-3 space-y-1 text-[13px]">
                {p.variables.map((v) => (
                  <li key={v.numero}>
                    <code className="font-mono">{`{{${v.numero}}}`}</code>{" "}
                    {v.dato}{" "}
                    <span className="text-muted-foreground">
                      (ej.: {v.ejemplo})
                    </span>
                  </li>
                ))}
              </ul>
            </article>
          ))}
        </section>
      )}
      <Toast mensaje={aviso} onCerrar={() => setAviso(null)} />
    </>
  );
}

function Dato({ titulo, children }: { titulo: string; children: ReactNode }) {
  return (
    <div className="min-w-0">
      <dt className="text-xs text-muted-foreground">{titulo}</dt>
      <dd className="mt-0.5 break-words font-medium">{children}</dd>
    </div>
  );
}

function Secreto({ listo }: { listo: boolean }) {
  return (
    <span
      className={cn(
        "inline-flex items-center gap-1.5 rounded-full px-2.5 py-1 text-xs font-medium",
        listo
          ? "bg-estado-exito text-estado-exito-foreground"
          : "bg-estado-advertencia text-estado-advertencia-foreground",
      )}
    >
      <span className="size-1.5 rounded-full bg-current" aria-hidden="true" />
      {listo ? "Configurado" : "Falta configurar"}
    </span>
  );
}
