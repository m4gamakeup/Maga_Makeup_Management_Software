"use client";

import { useEffect, useRef, useState } from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import {
  Ellipsis,
  House,
  MessageCircle,
  Package,
  Settings,
  ShoppingBag,
  Store,
  Truck,
  Users,
  Wallet,
} from "lucide-react";

import type { Role } from "@/lib/api";
import { cn } from "@/lib/utils";

/**
 * Secciones del panel. Una sección aparece cuando su primera HU está en main
 * (docs/diseno.md, sección 5). Por ahora: Inicio, Pedidos (HU01), Clientes (sección de apoyo
 * sin HU), Cartera (HU10), Inventario (HU02), Compras (HU07), Proveedores (HU06), Envíos WhatsApp
 * (HU12) y, solo para el Administrador, Configuración.
 */
const SECCIONES_COMUNES = [
  { ruta: "/", texto: "Inicio", Icono: House },
  { ruta: "/pedidos", texto: "Pedidos", Icono: ShoppingBag },
  { ruta: "/clientes", texto: "Clientes", Icono: Users },
  { ruta: "/cartera", texto: "Cartera", Icono: Wallet },
  { ruta: "/inventario", texto: "Inventario", Icono: Package },
  { ruta: "/compras", texto: "Compras", Icono: Truck },
  { ruta: "/proveedores", texto: "Proveedores", Icono: Store },
  { ruta: "/envios", texto: "Envíos WhatsApp", Icono: MessageCircle },
];
const CONFIGURACION = { ruta: "/configuracion", texto: "Configuración", Icono: Settings };

type Seccion = (typeof SECCIONES_COMUNES)[number];

/** En celular caben cinco posiciones: con más secciones, la quinta es "Más" y abre el resto. */
const POSICIONES_CELULAR = 5;

function esActiva(ruta: string, destino: string): boolean {
  return destino === "/" ? ruta === "/" : ruta.startsWith(destino);
}

/** Ícono y nombre de una posición de la barra de celular. */
function Posicion({
  activa,
  texto,
  Icono,
}: {
  activa: boolean;
  texto: string;
  Icono: Seccion["Icono"];
}) {
  return (
    <>
      <span
        className={cn(
          "flex h-7 w-12 items-center justify-center rounded-full transition-colors duration-150",
          activa && "bg-estado-marca text-primary",
        )}
      >
        <Icono className="size-5" strokeWidth={activa ? 2 : 1.5} aria-hidden="true" />
      </span>
      <span className="max-w-full truncate px-0.5">{texto}</span>
    </>
  );
}

/**
 * Menú del panel. En escritorio (desde 820 px) es una fila de pestañas bajo el logo; en celular
 * es una barra fija abajo con ícono y nombre, a la mano del pulgar (decisión de Sergio, 2 dic 2026;
 * docs/diseno.md, sección 5). Con más de 5 secciones, la quinta posición es "Más" y abre una hoja
 * con el resto (HU07 agregó Compras y HU06 Proveedores).
 */
export function MenuPanel({ rol }: { rol?: Role }) {
  const ruta = usePathname();
  const SECCIONES: Seccion[] =
    rol === "admin" ? [...SECCIONES_COMUNES, CONFIGURACION] : SECCIONES_COMUNES;
  const FIJAS =
    SECCIONES.length > POSICIONES_CELULAR ? SECCIONES.slice(0, POSICIONES_CELULAR - 1) : SECCIONES;
  const EN_MAS =
    SECCIONES.length > POSICIONES_CELULAR ? SECCIONES.slice(POSICIONES_CELULAR - 1) : [];
  const [masAbierto, setMasAbierto] = useState(false);
  const zonaMas = useRef<HTMLLIElement>(null);
  const enMasActiva = EN_MAS.some(({ ruta: destino }) => esActiva(ruta, destino));

  // La hoja "Más" se cierra con Esc o al tocar fuera de ella.
  useEffect(() => {
    if (!masAbierto) return;
    function alTocar(evento: PointerEvent) {
      if (!zonaMas.current?.contains(evento.target as Node)) setMasAbierto(false);
    }
    function alTeclear(evento: KeyboardEvent) {
      if (evento.key === "Escape") setMasAbierto(false);
    }
    document.addEventListener("pointerdown", alTocar);
    document.addEventListener("keydown", alTeclear);
    return () => {
      document.removeEventListener("pointerdown", alTocar);
      document.removeEventListener("keydown", alTeclear);
    };
  }, [masAbierto]);

  return (
    <>
      <nav aria-label="Secciones" className="mt-6 hidden md:block">
        <ul className="flex flex-wrap gap-1">
          {SECCIONES.map(({ ruta: destino, texto, Icono }) => {
            const activa = esActiva(ruta, destino);
            return (
              <li key={destino}>
                <Link
                  href={destino}
                  aria-current={activa ? "page" : undefined}
                  className={cn(
                    "inline-flex h-10 items-center gap-2 rounded-lg px-3 text-sm font-medium transition-colors duration-150",
                    activa
                      ? "bg-card text-foreground shadow-card"
                      : "text-muted-foreground hover:text-foreground",
                  )}
                >
                  <Icono
                    className={cn("size-[18px]", activa && "text-primary")}
                    strokeWidth={1.5}
                    aria-hidden="true"
                  />
                  {texto}
                </Link>
              </li>
            );
          })}
        </ul>
      </nav>

      <nav
        aria-label="Secciones"
        className="fixed inset-x-0 bottom-0 z-40 border-t border-border-soft bg-background/95 pb-[env(safe-area-inset-bottom)] backdrop-blur md:hidden"
      >
        <ul className="grid grid-cols-5">
          {FIJAS.map(({ ruta: destino, texto, Icono }) => {
            const activa = esActiva(ruta, destino);
            return (
              <li key={destino} className="min-w-0">
                <Link
                  href={destino}
                  aria-current={activa ? "page" : undefined}
                  className={cn(
                    "flex h-16 flex-col items-center justify-center gap-1 text-[11px] font-medium transition-colors duration-150",
                    activa ? "text-foreground" : "text-muted-foreground",
                  )}
                >
                  <Posicion activa={activa} texto={texto} Icono={Icono} />
                </Link>
              </li>
            );
          })}
          {EN_MAS.length > 0 && (
            <li ref={zonaMas} className="min-w-0">
              <button
                type="button"
                aria-expanded={masAbierto}
                aria-controls="menu-mas"
                onClick={() => setMasAbierto((abierto) => !abierto)}
                className={cn(
                  "flex h-16 w-full flex-col items-center justify-center gap-1 text-[11px] font-medium transition-colors duration-150",
                  enMasActiva || masAbierto ? "text-foreground" : "text-muted-foreground",
                )}
              >
                <Posicion activa={enMasActiva} texto="Más" Icono={Ellipsis} />
              </button>
              {masAbierto && (
                <ul
                  id="menu-mas"
                  className="absolute bottom-full right-2 mb-2 w-52 max-w-[calc(100vw-1rem)] overflow-hidden rounded-xl border border-border-soft bg-card py-1 shadow-card"
                >
                  {EN_MAS.map(({ ruta: destino, texto, Icono }) => {
                    const activa = esActiva(ruta, destino);
                    return (
                      <li key={destino}>
                        <Link
                          href={destino}
                          aria-current={activa ? "page" : undefined}
                          onClick={() => setMasAbierto(false)}
                          className={cn(
                            "flex h-12 items-center gap-3 px-4 text-sm font-medium transition-colors duration-150 hover:bg-fila-hover",
                            activa ? "text-foreground" : "text-muted-foreground",
                          )}
                        >
                          <Icono
                            className={cn("size-5", activa && "text-primary")}
                            strokeWidth={activa ? 2 : 1.5}
                            aria-hidden="true"
                          />
                          {texto}
                        </Link>
                      </li>
                    );
                  })}
                </ul>
              )}
            </li>
          )}
        </ul>
      </nav>
    </>
  );
}
