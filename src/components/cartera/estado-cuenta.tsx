"use client";

import { useCallback, useEffect, useState, type ReactNode } from "react";
import Link from "next/link";
import {
  ArrowLeft,
  CircleAlert,
  FileDown,
  HandCoins,
  LoaderCircle,
  ReceiptText,
  RotateCw,
  Send,
  UserX,
} from "lucide-react";

import {
  api,
  ApiError,
  type AbonoRegistrado,
  type CompraEstadoCuenta,
  type EstadoCuenta as Estado,
  type Id,
  type MovimientoEstadoCuenta,
  type PedidoEnCurso,
} from "@/lib/api";
import {
  formatearFechaConAnio,
  formatearFechaHora,
  formatearPesos,
  formatearTelefono,
} from "@/lib/formato";
import { cn } from "@/lib/utils";

import { claseBoton, Nota, Toast } from "../formulario";
import { PanelLateral } from "../panel-lateral";
import { EstadoDeuda } from "./estado-deuda";
import { RegistrarAbono, type DeudaAbonable } from "./registrar-abono";

type Carga =
  | { tipo: "cargando" }
  | { tipo: "listo"; estado: Estado }
  | { tipo: "no_existe" }
  | { tipo: "error" };

const MEDIOS: Record<string, string> = {
  efectivo: "Efectivo",
  transferencia_bancolombia: "Transferencia Bancolombia",
  transferencia_nequi: "Transferencia Nequi",
};

/**
 * Estado de cuenta de un cliente (HU11): compras a crédito con su valor, la cuota inicial, los
 * abonos y el saldo, y exportarlo a PDF. Desde aquí se registran abonos (HU14). Todo lo calcula
 * el backend; aquí solo se muestra.
 */
export function EstadoCuenta({ clienteId }: { clienteId: Id }) {
  const [carga, setCarga] = useState<Carga>({ tipo: "cargando" });

  const cargar = useCallback(
    async (signal?: AbortSignal) => {
      setCarga({ tipo: "cargando" });
      try {
        const estado = await api.estadoDeCuenta(clienteId, { signal, cache: "no-store" });
        setCarga({ tipo: "listo", estado });
      } catch (error) {
        if (signal?.aborted) return;
        // 404: no existe; 422: el enlace no trae un identificador válido.
        if (error instanceof ApiError && (error.status === 404 || error.status === 422)) {
          setCarga({ tipo: "no_existe" });
        } else {
          setCarga({ tipo: "error" });
        }
      }
    },
    [clienteId],
  );

  useEffect(() => {
    const control = new AbortController();
    // eslint-disable-next-line react-hooks/set-state-in-effect -- carga inicial desde la API
    void cargar(control.signal);
    return () => control.abort();
  }, [cargar]);

  /** Vuelve a pedir el estado de cuenta sin el esqueleto (después de un abono). */
  const recargar = useCallback(async () => {
    try {
      const estado = await api.estadoDeCuenta(clienteId, { cache: "no-store" });
      setCarga({ tipo: "listo", estado });
    } catch {
      // Si falla, queda lo que se veía; el aviso del abono ya confirmó el saldo nuevo.
    }
  }, [clienteId]);

  return (
    <>
      <Link
        href="/cartera"
        className="-ml-2 inline-flex min-h-10 items-center gap-1.5 rounded-lg px-2 text-sm text-muted-foreground transition-colors duration-150 hover:text-foreground"
      >
        <ArrowLeft className="size-4" strokeWidth={1.5} aria-hidden="true" />
        Cartera
      </Link>

      {carga.tipo === "cargando" && <EsqueletoEstadoCuenta />}

      {carga.tipo === "no_existe" && (
        <Aviso
          icono={<UserX className="size-8 text-muted-foreground" strokeWidth={1.5} aria-hidden="true" />}
          titulo="No encontramos este cliente"
          texto="Puede que el enlace esté incompleto. Búscalo de nuevo desde Cartera."
        >
          <Link href="/cartera" className={cn(claseBoton.secundario, "mt-4")}>
            Ir a Cartera
          </Link>
        </Aviso>
      )}

      {carga.tipo === "error" && (
        <div
          role="alert"
          className="mt-6 flex flex-wrap items-center justify-between gap-3 rounded-xl bg-card p-5 shadow-card"
        >
          <p className="flex items-center gap-2 text-sm">
            <CircleAlert
              className="size-5 shrink-0 text-estado-error-foreground"
              strokeWidth={1.5}
              aria-hidden="true"
            />
            No pudimos cargar el estado de cuenta.
          </p>
          <button type="button" onClick={() => void cargar()} className={claseBoton.secundario}>
            <RotateCw className="size-[18px]" strokeWidth={1.5} aria-hidden="true" />
            Reintentar
          </button>
        </div>
      )}

      {carga.tipo === "listo" && (
        <Contenido estado={carga.estado} clienteId={clienteId} onAbono={() => void recargar()} />
      )}
    </>
  );
}

function Contenido({
  estado,
  clienteId,
  onAbono,
}: {
  estado: Estado;
  clienteId: Id;
  onAbono: () => void;
}) {
  const sinMovimientos = estado.situacion === "sin_movimientos";
  // Deudas que reciben abonos: abiertas y con saldo, la más antigua primero (HU14).
  const abonables: DeudaAbonable[] = estado.compras
    .filter((c) => c.estado === "abierta" && c.saldo > 0)
    .map((c) => ({ deuda_id: c.deuda_id, pedido_id: c.pedido_id, fecha: c.fecha_compra, saldo: c.saldo }));
  const [abonando, setAbonando] = useState<{ deuda?: Id } | null>(null);
  const [aviso, setAviso] = useState<string | null>(null);
  const cerrarAviso = useCallback(() => setAviso(null), []);

  function registrado(resultado: AbonoRegistrado) {
    const compra = estado.compras.find((c) => c.deuda_id === resultado.deuda_id);
    const pedido = compra ? ` del pedido #${compra.pedido_id}` : "";
    setAbonando(null);
    setAviso(
      resultado.deuda_cerrada
        ? avisoDeCierre(resultado)
        : resultado.saldada
          ? `Abono registrado. La deuda${pedido} quedó saldada.`
          : `Abono registrado. Nuevo saldo${pedido}: ${formatearPesos(resultado.saldo)}.`,
    );
    onAbono();
  }

  return (
    <>
      <div className="mt-2 flex flex-wrap items-end justify-between gap-4">
        <div className="min-w-0">
          <p className="text-xs font-medium uppercase tracking-wide text-muted-foreground">
            Estado de cuenta
          </p>
          <h1 className="mt-2 text-balance break-words font-serif text-[30px] font-semibold leading-tight">
            {estado.cliente.nombre}
          </h1>
          <p className="mt-2 text-sm text-muted-foreground">
            <span className="whitespace-nowrap tabular-nums">
              {formatearTelefono(estado.cliente.telefono)}
            </span>{" "}
            · Consultado el{" "}
            <time dateTime={estado.fecha_consulta} className="whitespace-nowrap tabular-nums">
              {formatearFechaHora(estado.fecha_consulta)}
            </time>
          </p>
          {/* HU12 E3: fecha del último estado de cuenta enviado por WhatsApp. */}
          <p className="mt-1 text-sm text-muted-foreground">
            {estado.ultimo_envio ? (
              <>
                Último envío por WhatsApp:{" "}
                <time dateTime={estado.ultimo_envio.fecha} className="whitespace-nowrap tabular-nums">
                  {formatearFechaHora(estado.ultimo_envio.fecha)}
                </time>
                {estado.ultimo_envio.simulado && " (prueba, no le llegó)"}
              </>
            ) : (
              "Aún no se le ha enviado el estado de cuenta por WhatsApp."
            )}
          </p>
        </div>
        <div className="flex flex-wrap items-start gap-2 md:justify-end">
          {abonables.length > 0 && (
            <button type="button" onClick={() => setAbonando({})} className={claseBoton.principal}>
              <HandCoins className="size-[18px]" strokeWidth={1.5} aria-hidden="true" />
              Registrar abono
            </button>
          )}
          {!sinMovimientos && <EnviarWhatsApp clienteId={clienteId} onEnviado={onAbono} />}
          <ExportarPdf clienteId={clienteId} deshabilitado={sinMovimientos} />
        </div>
      </div>

      {estado.situacion === "sin_movimientos" ? (
        <Aviso
          icono={<ReceiptText className="size-8 text-muted-foreground" strokeWidth={1.5} aria-hidden="true" />}
          titulo="Sin movimientos"
          texto="Este cliente no tiene pedidos registrados, así que no hay estado de cuenta que mostrar o exportar."
        />
      ) : (
        <>
          <section
            aria-label="Saldo pendiente"
            className="mt-6 flex flex-wrap items-center justify-between gap-3 rounded-xl bg-card p-5 shadow-card"
          >
            <div>
              <p className="text-xs font-medium text-muted-foreground">Saldo pendiente</p>
              <p className="mt-1 font-serif text-[34px] font-semibold leading-none tabular-nums">
                {formatearPesos(estado.saldo_total)}
              </p>
            </div>
            <div className="sm:text-right">
              <EstadoDeuda estado={estado.situacion} />
              <p className="mt-1.5 text-xs text-muted-foreground">
                <span className="tabular-nums">{estado.compras.length}</span>{" "}
                {estado.compras.length === 1 ? "compra a crédito" : "compras a crédito"}
                {estado.pedidos_contado > 0 && (
                  <>
                    {" · "}
                    <span className="tabular-nums">{estado.pedidos_contado}</span> de contado
                  </>
                )}
              </p>
            </div>
          </section>

          {estado.situacion === "al_dia" && (
            <div className="mt-4">
              <Nota>El cliente está al día: no tiene saldo pendiente.</Nota>
            </div>
          )}

          <Movimientos movimientos={estado.movimientos} />

          {estado.compras.length > 0 && (
            <h2 className="mt-8 font-serif text-[22px] font-semibold">Detalle de compras a crédito</h2>
          )}
          <ol aria-label="Compras" className="mt-4 space-y-4">
            {estado.compras.map((compra) => (
              <Compra
                key={compra.deuda_id}
                compra={compra}
                onAbonar={
                  abonables.some((d) => d.deuda_id === compra.deuda_id)
                    ? () => setAbonando({ deuda: compra.deuda_id })
                    : undefined
                }
              />
            ))}
          </ol>

          <PedidosEnCurso pedidos={estado.pedidos_en_curso} />
        </>
      )}

      <PanelLateral
        abierto={abonando !== null && abonables.length > 0}
        onCerrar={() => setAbonando(null)}
        sobretitulo={estado.cliente.nombre}
        titulo="Registrar abono"
      >
        {abonando && abonables.length > 0 && (
          <RegistrarAbono
            deudas={abonables}
            deudaInicial={abonando.deuda}
            onRegistrado={registrado}
            onCancelar={() => setAbonando(null)}
          />
        )}
      </PanelLateral>
      <Toast mensaje={aviso} onCerrar={cerrarAviso} />
    </>
  );
}

/** "Compra", "Cuota inicial" o "Abono · Nequi", siempre con su pedido (HU15). */
function concepto(movimiento: MovimientoEstadoCuenta): string {
  if (movimiento.tipo === "compra") return "Compra a crédito";
  if (movimiento.tipo === "compra_contado") return "Compra de contado";
  if (movimiento.tipo === "cuota_inicial") return "Cuota inicial";
  const titulo = movimiento.tipo === "pago_contado" ? "Pago de contado" : "Abono";
  const medio = movimiento.medio ? MEDIOS[movimiento.medio] ?? movimiento.medio : null;
  return medio ? `${titulo} · ${medio}` : titulo;
}

/**
 * HU15 (RN07): todo lo que movió el saldo del cliente, por fecha, con el saldo después de cada
 * movimiento. Lo arma el backend en cada consulta: una deuda o un abono nuevos aparecen solos.
 */
function Movimientos({ movimientos }: { movimientos: MovimientoEstadoCuenta[] }) {
  if (movimientos.length === 0) return null;
  return (
    <section aria-labelledby="titulo-movimientos" className="mt-6 rounded-xl bg-card shadow-card">
      <div className="px-4 pt-4 md:px-5">
        <h2 id="titulo-movimientos" className="font-serif text-[22px] font-semibold">
          Movimientos
        </h2>
        <p className="mt-1 text-sm text-muted-foreground">
          Compras a crédito y de contado, cuotas iniciales, pagos y abonos por fecha, con el saldo
          después de cada uno.
        </p>
      </div>

      {/* Celular: una fila por movimiento con todos sus datos. */}
      <ol className="mt-3 divide-y divide-border-soft border-t border-border-soft md:hidden">
        {movimientos.map((m, i) => (
          <li key={i} className="flex items-start justify-between gap-3 px-4 py-3 text-sm">
            <div className="min-w-0">
              <p className="break-words font-medium">{concepto(m)}</p>
              <p className="text-xs text-muted-foreground">
                <time dateTime={m.fecha} className="tabular-nums">
                  {formatearFechaConAnio(m.fecha)}
                </time>{" "}
                · <span className="tabular-nums">Pedido #{m.pedido_id}</span>
              </p>
            </div>
            <div className="shrink-0 text-right">
              <p className="font-medium tabular-nums">
                {m.cargo > 0 ? formatearPesos(m.cargo) : `−${formatearPesos(m.abono)}`}
              </p>
              <p className="text-xs tabular-nums text-muted-foreground">
                Saldo {formatearPesos(m.saldo)}
              </p>
            </div>
          </li>
        ))}
      </ol>

      {/* Escritorio: tabla. */}
      <div className="mt-3 hidden md:block">
        <table className="w-full table-fixed text-sm">
          <thead>
            <tr className="text-left text-xs text-muted-foreground">
              <th scope="col" className="w-32 px-5 py-2 font-medium">Fecha</th>
              <th scope="col" className="px-3 py-2 font-medium">Movimiento</th>
              <th scope="col" className="w-32 px-3 py-2 text-right font-medium">Cargo</th>
              <th scope="col" className="w-32 px-3 py-2 text-right font-medium">Abono</th>
              <th scope="col" className="w-36 px-5 py-2 text-right font-medium">Saldo</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-border-soft border-t border-border-soft">
            {movimientos.map((m, i) => (
              <tr key={i}>
                <td className="px-5 py-2.5 tabular-nums text-muted-foreground">
                  <time dateTime={m.fecha}>{formatearFechaConAnio(m.fecha)}</time>
                </td>
                <td className="px-3 py-2.5">
                  <p className="break-words font-medium">{concepto(m)}</p>
                  <p className="text-xs tabular-nums text-muted-foreground">
                    Pedido #{m.pedido_id}
                  </p>
                </td>
                <td className="px-3 py-2.5 text-right tabular-nums">
                  {m.cargo > 0 ? formatearPesos(m.cargo) : ""}
                </td>
                <td className="px-3 py-2.5 text-right tabular-nums">
                  {m.abono > 0 ? `−${formatearPesos(m.abono)}` : ""}
                </td>
                <td className="px-5 py-2.5 text-right font-medium tabular-nums">
                  {formatearPesos(m.saldo)}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}

/**
 * Pedidos registrados que aún no suman al saldo (decisión de Sergio, 17 dic 2026): de contado
 * sin pagar, o a crédito antes de generar su deuda. Quedan como registro del cliente.
 */
/** El envío a cargo del cliente: lo que el valor del pedido tiene por encima de sus productos. */
function envioDe(pedido: PedidoEnCurso): number {
  return pedido.valor - pedido.productos.reduce((suma, linea) => suma + linea.subtotal, 0);
}

function PedidosEnCurso({ pedidos }: { pedidos: PedidoEnCurso[] }) {
  if (pedidos.length === 0) return null;
  return (
    <section aria-labelledby="titulo-en-curso" className="mt-8">
      <h2 id="titulo-en-curso" className="font-serif text-[22px] font-semibold">
        Pedidos en curso
      </h2>
      <p className="mt-1 text-sm text-muted-foreground">
        Aún no suman al saldo: los de contado esperan su pago y los de crédito todavía no generan
        deuda.
      </p>
      <ol className="mt-4 space-y-4">
        {pedidos.map((pedido) => (
          <li key={pedido.pedido_id} className="rounded-xl bg-card p-4 shadow-card md:p-5">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <h3 className="font-serif text-[19px] font-semibold">
                <span className="tabular-nums">Pedido #{pedido.pedido_id}</span>
                <span className="font-sans text-sm font-normal text-muted-foreground">
                  {" "}
                  ·{" "}
                  <time dateTime={pedido.fecha} className="whitespace-nowrap tabular-nums">
                    {formatearFechaConAnio(pedido.fecha)}
                  </time>
                </span>
              </h3>
              <span className="text-xs text-muted-foreground">
                {pedido.modalidad_pago === "contado"
                  ? "Contado · pendiente de pago"
                  : "Crédito · aún sin deuda"}
              </span>
            </div>
            <ul className="mt-3 space-y-1 text-sm">
              {pedido.productos.map((linea) => (
                <li key={linea.producto_id} className="flex items-start justify-between gap-3">
                  <span className="min-w-0 break-words">
                    {linea.nombre}{" "}
                    <span className="tabular-nums text-muted-foreground">× {linea.cantidad}</span>
                  </span>
                  <span className="shrink-0 tabular-nums">{formatearPesos(linea.subtotal)}</span>
                </li>
              ))}
            </ul>
            {envioDe(pedido) > 0 && (
              <p className="mt-1 flex justify-between gap-3 text-sm text-muted-foreground">
                <span>Envío</span>
                <span className="tabular-nums">{formatearPesos(envioDe(pedido))}</span>
              </p>
            )}
            <p className="mt-3 flex justify-between gap-3 border-t border-border-soft pt-3 text-sm font-medium">
              <span>Valor del pedido</span>
              <span className="tabular-nums">{formatearPesos(pedido.valor)}</span>
            </p>
          </li>
        ))}
      </ol>
    </section>
  );
}

/** HU16 (RN08): qué hizo solo el sistema al dejar la deuda en $0. */
function avisoDeCierre(r: AbonoRegistrado): string {
  const pedido = r.pedido_cerrado
    ? `el pedido #${r.pedido_id} pasó a Cerrado`
    : `el pedido #${r.pedido_id} pasará a Cerrado cuando se entregue`;
  const lista =
    r.saldo_cliente > 0
      ? `El cliente sigue en la lista de deudores con ${formatearPesos(r.saldo_cliente)} de sus otras deudas.`
      : "El cliente salió de la lista de deudores.";
  return `Saldo en $0. Se cerró la deuda y ${pedido}. ${lista}`;
}

function Compra({ compra, onAbonar }: { compra: CompraEstadoCuenta; onAbonar?: () => void }) {
  return (
    <li className="rounded-xl bg-card shadow-card">
      <div className="flex flex-wrap items-center justify-between gap-2 px-4 pt-4 md:px-5">
        <h2 className="font-serif text-[19px] font-semibold">
          <span className="tabular-nums">Pedido #{compra.pedido_id}</span>
          <span className="font-sans text-sm font-normal text-muted-foreground">
            {" "}
            ·{" "}
            <time dateTime={compra.fecha_compra} className="whitespace-nowrap tabular-nums">
              {formatearFechaConAnio(compra.fecha_compra)}
            </time>
          </span>
        </h2>
        <span className="flex flex-wrap items-center gap-2">
          {compra.cerrada_en && (
            <span className="text-xs text-muted-foreground">
              Cerrada el{" "}
              <time dateTime={compra.cerrada_en} className="whitespace-nowrap tabular-nums">
                {formatearFechaConAnio(compra.cerrada_en)}
              </time>
            </span>
          )}
          <EstadoDeuda estado={compra.estado} />
        </span>
      </div>

      {/* Celular: tarjetas con todos los datos de cada producto. */}
      <ul className="mt-3 divide-y divide-border-soft border-y border-border-soft md:hidden">
        {compra.productos.map((linea) => (
          <li key={linea.producto_id} className="flex items-start justify-between gap-3 px-4 py-3 text-sm">
            <div className="min-w-0">
              <p className="break-words font-medium">{linea.nombre}</p>
              <p className="break-words text-xs text-muted-foreground">
                {[linea.marca, linea.peso].filter(Boolean).join(" · ")}
              </p>
              <p className="text-xs tabular-nums text-muted-foreground">
                {linea.cantidad} × {formatearPesos(linea.valor_unitario)}
              </p>
            </div>
            <p className="shrink-0 font-medium tabular-nums">{formatearPesos(linea.subtotal)}</p>
          </li>
        ))}
      </ul>

      {/* Escritorio: tabla. */}
      <div className="mt-3 hidden md:block">
        {/* Columnas fijas: todas las compras quedan alineadas entre sí. */}
        <table className="w-full table-fixed text-sm">
          <thead>
            <tr className="text-left text-xs text-muted-foreground">
              <th scope="col" className="px-5 py-2 font-medium">Producto</th>
              <th scope="col" className="w-24 px-3 py-2 text-right font-medium">Cantidad</th>
              <th scope="col" className="w-36 px-3 py-2 text-right font-medium">Valor unitario</th>
              <th scope="col" className="w-36 px-5 py-2 text-right font-medium">Subtotal</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-border-soft border-y border-border-soft">
            {compra.productos.map((linea) => (
              <tr key={linea.producto_id}>
                <td className="px-5 py-2.5">
                  <p className="break-words font-medium">{linea.nombre}</p>
                  <p className="break-words text-xs text-muted-foreground">
                    {[linea.marca, linea.peso].filter(Boolean).join(" · ")}
                  </p>
                </td>
                <td className="px-3 py-2.5 text-right tabular-nums">{linea.cantidad}</td>
                <td className="px-3 py-2.5 text-right tabular-nums">
                  {formatearPesos(linea.valor_unitario)}
                </td>
                <td className="px-5 py-2.5 text-right tabular-nums">
                  {formatearPesos(linea.subtotal)}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <dl className="space-y-1.5 px-4 py-4 text-sm md:ml-auto md:max-w-sm md:px-5">
        <Fila etiqueta="Productos" valor={formatearPesos(compra.valor_total)} />
        {compra.costo_envio > 0 && <Fila etiqueta="Envío" valor={formatearPesos(compra.costo_envio)} />}
        <Fila etiqueta="Valor de la compra" valor={formatearPesos(compra.valor_compra)} fuerte />
        {compra.cuota_inicial > 0 && (
          <Fila etiqueta="Cuota inicial pagada" valor={`−${formatearPesos(compra.cuota_inicial)}`} />
        )}
        {compra.abonos.length === 0 ? (
          <Fila etiqueta="Abonos" valor="Sin abonos" />
        ) : (
          compra.abonos.map((abono) => (
            <Fila
              key={abono.id}
              etiqueta={`Abono · ${formatearFechaConAnio(abono.fecha)} · ${MEDIOS[abono.medio] ?? abono.medio}`}
              valor={`−${formatearPesos(abono.valor)}`}
            />
          ))
        )}
        <div className="border-t border-border-soft pt-1.5">
          <Fila etiqueta="Saldo" valor={formatearPesos(compra.saldo)} fuerte />
        </div>
      </dl>
      {onAbonar && (
        <div className="flex justify-end px-4 pb-4 md:px-5">
          <button type="button" onClick={onAbonar} className={claseBoton.secundario}>
            <HandCoins className="size-[18px]" strokeWidth={1.5} aria-hidden="true" />
            Registrar abono
          </button>
        </div>
      )}
    </li>
  );
}

function Fila({ etiqueta, valor, fuerte }: { etiqueta: string; valor: string; fuerte?: boolean }) {
  return (
    <div className="flex items-baseline justify-between gap-4">
      <dt className={cn("min-w-0 break-words", fuerte ? "font-medium" : "text-muted-foreground")}>
        {etiqueta}
      </dt>
      <dd className={cn("shrink-0 tabular-nums", fuerte && "font-medium")}>{valor}</dd>
    </div>
  );
}

function ExportarPdf({ clienteId, deshabilitado }: { clienteId: Id; deshabilitado: boolean }) {
  const [exportando, setExportando] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [aviso, setAviso] = useState<string | null>(null);
  const cerrarAviso = useCallback(() => setAviso(null), []);

  async function exportar() {
    setExportando(true);
    setError(null);
    try {
      const { contenido, nombre } = await api.estadoDeCuentaPdf(clienteId);
      const url = URL.createObjectURL(contenido);
      const enlace = document.createElement("a");
      enlace.href = url;
      enlace.download = nombre;
      document.body.append(enlace);
      enlace.click();
      enlace.remove();
      setTimeout(() => URL.revokeObjectURL(url), 1000);
      setAviso("Descargamos el estado de cuenta en PDF.");
    } catch (causa) {
      setError(
        causa instanceof ApiError && causa.status === 409
          ? causa.message
          : "No pudimos generar el PDF. Intenta de nuevo.",
      );
    } finally {
      setExportando(false);
    }
  }

  return (
    <div className="flex flex-col items-start gap-2 md:items-end">
      <button
        type="button"
        onClick={() => void exportar()}
        disabled={deshabilitado || exportando}
        aria-describedby={deshabilitado ? "exportar-pdf-motivo" : undefined}
        className={claseBoton.secundario}
      >
        {exportando ? (
          <LoaderCircle className="size-[18px] animate-spin" strokeWidth={1.5} aria-hidden="true" />
        ) : (
          <FileDown className="size-[18px]" strokeWidth={1.5} aria-hidden="true" />
        )}
        {exportando ? "Generando PDF…" : "Exportar PDF"}
      </button>
      {deshabilitado && (
        <p id="exportar-pdf-motivo" className="text-[12.5px] text-muted-foreground">
          No hay movimientos para exportar.
        </p>
      )}
      {error && <Nota tono="error">{error}</Nota>}
      <Toast mensaje={aviso} onCerrar={cerrarAviso} />
    </div>
  );
}

/** HU12 E2: envía el estado de cuenta en PDF por WhatsApp solo a este cliente, con saldo o al día
 * (decisión de Sergio, 16 dic 2026). */
function EnviarWhatsApp({ clienteId, onEnviado }: { clienteId: Id; onEnviado: () => void }) {
  const [enviando, setEnviando] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [aviso, setAviso] = useState<string | null>(null);
  const cerrarAviso = useCallback(() => setAviso(null), []);

  async function enviar() {
    setEnviando(true);
    setError(null);
    try {
      const envio = await api.enviarEstadoCuenta(clienteId);
      if (envio.estado_entrega === "failed") {
        setError(`No se pudo enviar: ${envio.error ?? "WhatsApp rechazó el mensaje"}.`);
      } else {
        setAviso(
          envio.simulado
            ? "Envío registrado en modo de prueba: al cliente no le llega nada."
            : "Estado de cuenta enviado por WhatsApp.",
        );
        onEnviado();
      }
    } catch (causa) {
      setError(
        causa instanceof ApiError && causa.status === 409
          ? causa.message
          : "No pudimos enviar. Intenta de nuevo.",
      );
    } finally {
      setEnviando(false);
    }
  }

  return (
    <div className="flex flex-col items-start gap-2 md:items-end">
      <button
        type="button"
        onClick={() => void enviar()}
        disabled={enviando}
        className={claseBoton.secundario}
      >
        {enviando ? (
          <LoaderCircle className="size-[18px] animate-spin" strokeWidth={1.5} aria-hidden="true" />
        ) : (
          <Send className="size-[18px]" strokeWidth={1.5} aria-hidden="true" />
        )}
        {enviando ? "Enviando…" : "Enviar por WhatsApp"}
      </button>
      {error && <Nota tono="error">{error}</Nota>}
      <Toast mensaje={aviso} onCerrar={cerrarAviso} />
    </div>
  );
}

function Aviso({
  icono,
  titulo,
  texto,
  children,
}: {
  icono: ReactNode;
  titulo: string;
  texto: string;
  children?: ReactNode;
}) {
  return (
    <div className="mt-6 flex flex-col items-center rounded-xl bg-card px-5 py-14 text-center shadow-card">
      {icono}
      <p className="mt-3 font-serif text-xl font-semibold">{titulo}</p>
      <p className="mt-1 max-w-sm text-pretty text-sm text-muted-foreground">{texto}</p>
      {children}
    </div>
  );
}

/** Forma del contenido mientras carga (docs/diseno.md, "Estados obligatorios"). */
export function EsqueletoEstadoCuenta() {
  return (
    <div aria-label="Cargando estado de cuenta" className="mt-2">
      <div className="h-3 w-28 animate-pulse rounded bg-muted" />
      <div className="mt-3 h-8 w-64 max-w-full animate-pulse rounded-lg bg-muted" />
      <div className="mt-3 h-4 w-72 max-w-full animate-pulse rounded bg-muted" />
      <div className="mt-6 h-24 animate-pulse rounded-xl bg-muted" />
      {Array.from({ length: 2 }, (_, i) => (
        <div key={i} className="mt-4 h-48 animate-pulse rounded-xl bg-muted" />
      ))}
    </div>
  );
}
