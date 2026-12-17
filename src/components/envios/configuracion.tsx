"use client";

import {
  useCallback,
  useEffect,
  useState,
  type FormEvent,
  type ReactNode,
} from "react";
import Link from "next/link";
import { CircleAlert, Copy, PlugZap, RotateCw } from "lucide-react";

import {
  api,
  ApiError,
  type ConexionWhatsAppNueva,
  type EstadoWhatsApp,
  type PlantillaWhatsApp,
  type ProveedorWhatsApp,
  type SecretoWhatsApp,
} from "@/lib/api";
import { formatearFechaHora } from "@/lib/formato";
import { cn } from "@/lib/utils";

import {
  Campo,
  claseBoton,
  claseCampo,
  claseCampoError,
  Nota,
  propsError,
  Toast,
} from "../formulario";
import { useCurrentUser } from "../session-panel";

type Pestana = "conexion" | "plantillas";
type Carga =
  | { tipo: "cargando" }
  | { tipo: "listo"; estado: EstadoWhatsApp; plantillas: PlantillaWhatsApp[] }
  | { tipo: "error" };

const NOMBRE_PROVEEDOR: Record<ProveedorWhatsApp, string> = {
  cloud_api: "Cloud API de Meta",
  ultramsg: "UltraMsg",
};

const PESTANAS: { valor: Pestana; texto: string }[] = [
  { valor: "conexion", texto: "Conexión" },
  { valor: "plantillas", texto: "Plantillas" },
];

/**
 * Configuración (solo Administrador, docs/diseno.md): la conexión de WhatsApp y las plantillas
 * (HU12, ADR 0002). El proveedor se alterna entre la Cloud API de Meta y UltraMsg (decisión de
 * Sergio, 16 dic 2026); con UltraMsg el mismo texto sale sin plantillas aprobadas. El Administrador escribe aquí el token, los IDs y los
 * secretos (se guardan cifrados y nunca se vuelven a mostrar); Vercel queda de respaldo.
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
  const [pestana, setPestana] = useState<Pestana>("conexion");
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
      const nombre =
        carga.tipo === "listo"
          ? NOMBRE_PROVEEDOR[carga.estado.proveedor]
          : "WhatsApp";
      setAviso(
        `Conexión con ${nombre} correcta${numero ? `: número ${numero}` : ""}.`,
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

      {carga.tipo === "listo" && pestana === "conexion" && (
        <div className="mt-6 space-y-6">
          <FormConexion
            estado={carga.estado}
            onGuardado={(estado, texto) => {
              setCarga({ ...carga, estado });
              setAviso(texto);
            }}
          />
          <section className="space-y-5 rounded-xl bg-card p-5 shadow-card">
            <h2 className="font-serif text-xl font-semibold">Estado</h2>
            <dl className="grid gap-x-6 gap-y-3 text-sm sm:grid-cols-2">
              <Dato titulo="Proveedor en uso">
                {NOMBRE_PROVEEDOR[carga.estado.proveedor]}
                {carga.estado.proveedor_origen === "entorno" &&
                  " (desde Vercel)"}
              </Dato>
              {carga.estado.proveedor === "cloud_api" && (
                <Dato titulo="Webhook (pégalo en Meta)">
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
                          .then(() =>
                            setAviso("Dirección del webhook copiada."),
                          )
                      }
                      className={cn(
                        claseBoton.secundario,
                        "h-8 px-2 text-[13px]",
                      )}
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
              )}
              {carga.estado.proveedor === "cloud_api" && (
                <Dato titulo="Último aviso de Meta">
                  {carga.estado.ultimo_evento_webhook
                    ? formatearFechaHora(carga.estado.ultimo_evento_webhook)
                    : "Ninguno todavía"}
                </Dato>
              )}
              <Dato titulo="Envíos fallidos (15 días)">
                <Link
                  href="/envios"
                  className="tabular-nums underline underline-offset-2"
                >
                  {carga.estado.envios_fallidos_15_dias}
                </Link>
              </Dato>
              <Dato titulo="Última modificación">
                {carga.estado.actualizado_en
                  ? formatearFechaHora(carga.estado.actualizado_en)
                  : "Sin guardar en la app"}
              </Dato>
            </dl>
            {errorPrueba && <Nota tono="error">{errorPrueba}</Nota>}
            <button
              type="button"
              onClick={() => void probar()}
              disabled={probando || !carga.estado.configurado}
              className={claseBoton.secundario}
            >
              <PlugZap
                className="size-[18px]"
                strokeWidth={1.5}
                aria-hidden="true"
              />
              {probando ? "Probando…" : "Probar conexión"}
            </button>
          </section>
        </div>
      )}

      {carga.tipo === "listo" && pestana === "plantillas" && (
        <section className="mt-6 space-y-4">
          {carga.estado.proveedor === "ultramsg" ? (
            <Nota>
              Con UltraMsg no se usan plantillas de Meta: este mismo texto, con
              los datos de cada cliente, sale como mensaje junto al PDF del
              estado de cuenta.
            </Nota>
          ) : (
            <Nota>
              Las plantillas se crean en Meta con el script del repositorio y
              Meta las aprueba como utilidad. Aquí se ve el texto exacto y qué
              dato va en cada variable.
            </Nota>
          )}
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

type Errores = Record<string, string>;

const SECRETOS: {
  campo: SecretoWhatsApp;
  etiqueta: string;
  listo: (e: EstadoWhatsApp) => boolean;
}[] = [
  {
    campo: "access_token",
    etiqueta: "Token de acceso",
    listo: (e) => e.token_configurado,
  },
  {
    campo: "app_secret",
    etiqueta: "Secreto de la app",
    listo: (e) => e.app_secret_configurado,
  },
  {
    campo: "verify_token",
    etiqueta: "Token de verificación del webhook",
    listo: (e) => e.verify_token_configurado,
  },
];

/**
 * Conexión con Meta (decisión de Sergio, 15 dic 2026): el Administrador la escribe aquí en vez de
 * en Vercel. Los secretos se guardan cifrados y nunca vuelven a mostrarse: un campo en blanco
 * conserva el que ya está.
 */
function FormConexion({
  estado,
  onGuardado,
}: {
  estado: EstadoWhatsApp;
  onGuardado: (estado: EstadoWhatsApp, aviso: string) => void;
}) {
  const [datos, setDatos] = useState<ConexionWhatsAppNueva>({
    phone_number_id:
      estado.origen.phone_number_id === "app" ? estado.phone_number_id : "",
    business_account_id:
      estado.origen.business_account_id === "app"
        ? estado.business_account_id
        : "",
    app_id: estado.origen.app_id === "app" ? estado.app_id : "",
    api_version: estado.api_version,
    access_token: "",
    app_secret: "",
    verify_token: "",
    modo_prueba: estado.modo_prueba_guardado,
    proveedor: estado.proveedor,
    ultramsg_instance_id:
      estado.origen.ultramsg_instance_id === "app"
        ? estado.ultramsg_instance_id
        : "",
    ultramsg_token: "",
  });
  const esUltraMsg = datos.proveedor === "ultramsg";
  const [errores, setErrores] = useState<Errores>({});
  const [guardando, setGuardando] = useState(false);

  function cambiar(
    campo: keyof ConexionWhatsAppNueva,
    valor: string | boolean,
  ) {
    setDatos((d) => ({ ...d, [campo]: valor }));
    setErrores((e) => ({ ...e, [campo]: "", form: "" }));
  }

  async function guardar(evento: FormEvent) {
    evento.preventDefault();
    if (guardando) return;
    setGuardando(true);
    setErrores({});
    try {
      const nuevo = await api.guardarWhatsApp(datos);
      setDatos((d) => ({
        ...d,
        access_token: "",
        app_secret: "",
        verify_token: "",
        ultramsg_token: "",
      }));
      onGuardado(
        nuevo,
        `Conexión guardada: WhatsApp sale por ${NOMBRE_PROVEEDOR[nuevo.proveedor]}.`,
      );
    } catch (e) {
      setErrores(
        e instanceof ApiError && e.status === 422
          ? e.fields
          : {
              form: "No pudimos guardar. Revisa tu conexión e inténtalo de nuevo.",
            },
      );
    } finally {
      setGuardando(false);
    }
  }

  async function quitar(campo: SecretoWhatsApp, etiqueta: string) {
    try {
      onGuardado(
        await api.borrarSecretoWhatsApp(campo),
        `${etiqueta} quitado de la app.`,
      );
    } catch {
      setErrores({ form: "No pudimos quitarlo. Inténtalo de nuevo." });
    }
  }

  const desdeVercel = (campo: string) =>
    estado.origen[campo] === "entorno"
      ? "En blanco se usa el de Vercel."
      : undefined;

  return (
    <form
      noValidate
      onSubmit={guardar}
      className="space-y-5 rounded-xl bg-card p-5 shadow-card"
      aria-labelledby="titulo-conexion"
    >
      <div>
        <h2 id="titulo-conexion" className="font-serif text-xl font-semibold">
          Conexión con WhatsApp
        </h2>
        <p className="mt-1 text-pretty text-sm text-muted-foreground">
          {esUltraMsg
            ? "Los datos salen del panel de UltraMsg (la instancia vinculada al WhatsApp que envía). El token se guarda cifrado y no se vuelve a mostrar."
            : "Los datos salen de la app de Meta (WhatsApp → Configuración de la API). El token y los secretos se guardan cifrados y no se vuelven a mostrar."}
        </p>
      </div>

      <fieldset>
        <legend className="text-sm font-medium">Proveedor</legend>
        <div
          role="radiogroup"
          className="mt-2 grid grid-cols-2 gap-1 rounded-lg bg-muted p-1 sm:max-w-sm"
        >
          {(Object.keys(NOMBRE_PROVEEDOR) as ProveedorWhatsApp[]).map(
            (valor) => (
              <button
                key={valor}
                type="button"
                role="radio"
                aria-checked={datos.proveedor === valor}
                onClick={() => cambiar("proveedor", valor)}
                className={cn(
                  "h-10 rounded-md px-2 text-sm font-medium transition-colors duration-150",
                  datos.proveedor === valor
                    ? "bg-card text-foreground shadow-card"
                    : "text-muted-foreground hover:text-foreground",
                )}
              >
                {valor === "cloud_api" ? "Cloud API" : "UltraMsg"}
              </button>
            ),
          )}
        </div>
        {datos.proveedor !== estado.proveedor && (
          <p className="mt-2 text-[13px] text-muted-foreground">
            Guarda la conexión para empezar a enviar por{" "}
            {NOMBRE_PROVEEDOR[datos.proveedor]}.
          </p>
        )}
      </fieldset>
      {estado.modo_prueba && (
        <Nota tono="advertencia">
          Modo de prueba: los envíos se registran pero no salen hacia Meta ni
          llegan a los clientes.
          {!estado.configurado &&
            (estado.proveedor === "ultramsg"
              ? " Falta el ID de la instancia o el token de UltraMsg."
              : " Falta el token o el ID del número.")}
          {estado.modo_prueba_entorno &&
            " Lo fuerza WHATSAPP_TEST_MODE en Vercel."}
        </Nota>
      )}
      {errores.form && <Nota tono="error">{errores.form}</Nota>}

      {esUltraMsg ? (
        <FormUltraMsg
          estado={estado}
          instancia={datos.ultramsg_instance_id}
          token={datos.ultramsg_token}
          errores={errores}
          onCambiar={cambiar}
          onQuitar={() => void quitar("ultramsg_token", "Token de UltraMsg")}
        />
      ) : (
        <>
          <div className="grid gap-4 sm:grid-cols-2">
            {(
              [
                ["phone_number_id", "ID del número de teléfono"],
                ["business_account_id", "ID de la cuenta de WhatsApp Business"],
                ["app_id", "ID de la app (para crear plantillas)"],
              ] as const
            ).map(([campo, etiqueta]) => (
              <Campo
                key={campo}
                id={`wa-${campo}`}
                etiqueta={etiqueta}
                error={errores[campo]}
                ayuda={desdeVercel(campo)}
              >
                <input
                  {...propsError(`wa-${campo}`, errores[campo])}
                  inputMode="numeric"
                  autoComplete="off"
                  value={datos[campo]}
                  onChange={(e) => cambiar(campo, e.target.value)}
                  className={cn(
                    claseCampo,
                    "tabular-nums",
                    errores[campo] && claseCampoError,
                  )}
                />
              </Campo>
            ))}
            <Campo
              id="wa-api_version"
              etiqueta="Versión de la Graph API"
              error={errores.api_version}
              ayuda="Por ejemplo v26.0."
            >
              <input
                {...propsError("wa-api_version", errores.api_version)}
                autoComplete="off"
                value={datos.api_version}
                onChange={(e) => cambiar("api_version", e.target.value)}
                className={cn(
                  claseCampo,
                  errores.api_version && claseCampoError,
                )}
              />
            </Campo>
          </div>

          <div className="space-y-4">
            {SECRETOS.map(({ campo, etiqueta, listo }) => {
              const guardado = estado.origen[campo] === "app";
              const ayuda = listo(estado)
                ? `${guardado ? "Guardado en la app" : "Configurado en Vercel"}${
                    campo === "access_token" && estado.token_final
                      ? ` (termina en ${estado.token_final})`
                      : ""
                  }. Déjalo en blanco para conservarlo.`
                : "Falta configurarlo.";
              return (
                <div key={campo} className="flex flex-wrap items-end gap-2">
                  <Campo
                    id={`wa-${campo}`}
                    etiqueta={etiqueta}
                    error={errores[campo]}
                    ayuda={ayuda}
                    className="min-w-0 flex-1 basis-56"
                  >
                    <input
                      {...propsError(`wa-${campo}`, errores[campo])}
                      type="password"
                      autoComplete="new-password"
                      value={datos[campo]}
                      onChange={(e) => cambiar(campo, e.target.value)}
                      className={cn(
                        claseCampo,
                        errores[campo] && claseCampoError,
                      )}
                    />
                  </Campo>
                  {guardado && (
                    <button
                      type="button"
                      onClick={() => void quitar(campo, etiqueta)}
                      className={cn(claseBoton.secundario, "mb-6")}
                    >
                      Quitar
                    </button>
                  )}
                </div>
              );
            })}
          </div>
        </>
      )}

      <label className="flex items-start gap-3 text-sm">
        <input
          type="checkbox"
          checked={datos.modo_prueba}
          onChange={(e) => cambiar("modo_prueba", e.target.checked)}
          className="mt-0.5 size-4 accent-primary"
        />
        <span>
          <span className="font-medium">Modo de prueba</span>
          <span className="block text-muted-foreground">
            Con él activo los envíos se registran, pero a los clientes no les
            llega nada.
          </span>
        </span>
      </label>

      <button
        type="submit"
        disabled={guardando}
        className={claseBoton.principal}
      >
        {guardando ? "Guardando…" : "Guardar conexión"}
      </button>
    </form>
  );
}

/** UltraMsg (ultramsg.com): ID de la instancia y su token. Sin plantillas ni webhook. */
function FormUltraMsg({
  estado,
  instancia,
  token,
  errores,
  onCambiar,
  onQuitar,
}: {
  estado: EstadoWhatsApp;
  instancia: string;
  token: string;
  errores: Errores;
  onCambiar: (campo: keyof ConexionWhatsAppNueva, valor: string) => void;
  onQuitar: () => void;
}) {
  const guardado = estado.origen.ultramsg_token === "app";
  const ayudaToken = estado.ultramsg_token_configurado
    ? `${guardado ? "Guardado en la app" : "Configurado en Vercel"}${
        estado.ultramsg_token_final
          ? ` (termina en ${estado.ultramsg_token_final})`
          : ""
      }. Déjalo en blanco para conservarlo.`
    : "Falta configurarlo.";
  return (
    <div className="space-y-4">
      <Campo
        id="wa-ultramsg_instance_id"
        etiqueta="ID de la instancia"
        error={errores.ultramsg_instance_id}
        ayuda={
          estado.origen.ultramsg_instance_id === "entorno"
            ? "En blanco se usa el de Vercel."
            : "Por ejemplo instance12345."
        }
      >
        <input
          {...propsError(
            "wa-ultramsg_instance_id",
            errores.ultramsg_instance_id,
          )}
          autoComplete="off"
          value={instancia}
          onChange={(e) => onCambiar("ultramsg_instance_id", e.target.value)}
          className={cn(
            claseCampo,
            errores.ultramsg_instance_id && claseCampoError,
          )}
        />
      </Campo>
      <div className="flex flex-wrap items-end gap-2">
        <Campo
          id="wa-ultramsg_token"
          etiqueta="Token de la instancia"
          error={errores.ultramsg_token}
          ayuda={ayudaToken}
          className="min-w-0 flex-1 basis-56"
        >
          <input
            {...propsError("wa-ultramsg_token", errores.ultramsg_token)}
            type="password"
            autoComplete="new-password"
            value={token}
            onChange={(e) => onCambiar("ultramsg_token", e.target.value)}
            className={cn(
              claseCampo,
              errores.ultramsg_token && claseCampoError,
            )}
          />
        </Campo>
        {guardado && (
          <button
            type="button"
            onClick={onQuitar}
            className={cn(claseBoton.secundario, "mb-6")}
          >
            Quitar
          </button>
        )}
      </div>
    </div>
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
