/**
 * API client (FastAPI under /api). The frontend never queries business tables directly:
 * everything goes through here. The session travels on its own in the httpOnly cookie the
 * backend sets on login (ADR 0003); the frontend never sees the token.
 */

export type Health = {
  status: "ok";
  service: string;
  version: string;
};

export type Role = "admin" | "duena" | "contador";

export type CurrentUser = {
  document: string;
  name: string;
  role: Role;
  /** Logged in with the temporary password: must change it before using the system. */
  must_change_password: boolean;
};

/** How each role is written in the interface (docs/diseno.md). */
export const ROLE_LABEL: Record<Role, string> = {
  admin: "Administrador",
  duena: "Dueña",
  contador: "Contador",
};

/** Where someone with a temporary password is sent (src/app/change-password). */
export const CHANGE_PASSWORD_PATH = "/change-password";

/** Ids de la base: enteros que suben de uno en uno (1, 2, 3...). El de un pedido es su número. */
export type Id = number;

type ValidationError = { loc: (string | number)[]; msg: string };

export class ApiError extends Error {
  constructor(
    public readonly status: number,
    message: string,
    /** 422 errors by field, e.g. { document: "Escribe tu número de documento..." }. */
    public readonly fields: Record<string, string> = {},
    /** The same 422 errors by full path without "body", e.g. { "lineas.0.cantidad": "..." }. */
    public readonly paths: Record<string, string> = {},
    /** 409: id of the record that already exists, so the interface can open it. */
    public readonly existenteId: Id | null = null,
  ) {
    super(message);
    this.name = "ApiError";
  }
}

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`/api${path}`, {
    credentials: "same-origin",
    ...init,
    headers: { Accept: "application/json", ...init?.headers },
  });
  if (!response.ok) {
    let message = `La API respondió ${response.status}`;
    const fields: Record<string, string> = {};
    const paths: Record<string, string> = {};
    let existenteId: Id | null = null;
    try {
      const body = (await response.json()) as {
        detail?: string | ValidationError[];
        existente_id?: Id;
      };
      if (typeof body.detail === "string") message = body.detail;
      if (body.existente_id) existenteId = body.existente_id;
      if (Array.isArray(body.detail)) {
        for (const error of body.detail) {
          fields[String(error.loc.at(-1))] = error.msg;
          paths[error.loc.filter((part) => part !== "body").join(".")] =
            error.msg;
        }
      }
    } catch {
      // Not JSON: keep the generic message.
    }
    throw new ApiError(response.status, message, fields, paths, existenteId);
  }
  if (response.status === 204) return undefined as T;
  return (await response.json()) as T;
}

// --- HU01 · Pedidos, clientes y productos ---------------------------------------------

export type ModalidadPago = "contado" | "credito";
export type ModalidadEntrega = "domicilio" | "bodega";

/** Valores de pedidos.estado (docs/arquitectura.md#estados-del-pedido). */
export type EstadoPedido =
  | "registrado"
  | "cuota_inicial_por_fijar"
  | "esperando_cuota_inicial"
  | "cuota_inicial_abonada"
  | "autorizado"
  | "listo_para_recoger"
  | "despachado"
  | "entregado"
  | "cerrado";

/** Valores de pedidos.estado_pago (solo contado). */
export type EstadoPago = "pendiente_de_pago" | "pagado";

export type Cliente = {
  id: Id;
  nombre: string;
  telefono: string;
  direccion_trabajo: string;
  direccion_residencia: string;
  numero_local: string | null;
  acepta_whatsapp: boolean;
};

export type ClienteNuevo = Omit<Cliente, "id">;

/** Fila de la sección Clientes: datos del cliente y su saldo pendiente (RN07, lo calcula el backend). */
export type ClienteEnLista = Cliente & {
  saldo_pendiente: number;
  /** HU12 E3: fecha del último estado de cuenta enviado por WhatsApp (null si nunca). */
  ultimo_envio_estado_cuenta?: string | null;
};

export type Producto = {
  id: Id;
  nombre: string;
  marca: string;
  peso: string | null;
  precio_compra: number;
  valor_venta: number;
  existencia: number;
  /** HU02: existencia 0. Lo decide el backend. */
  agotado: boolean;
  /** False: desactivado en Inventario; no sale en Nuevo pedido. */
  activo: boolean;
  /** Precio de compra en cada proveedor, del más alto al más bajo. `precio_compra` es el más alto. */
  proveedores: PrecioProveedor[];
  /** Ruta de la API que entrega la imagen (exige sesión). */
  imagen_url: string;
};

/** Precio de compra de un producto en un proveedor. Sin proveedor: `proveedor_id` null. */
export type PrecioProveedor = {
  proveedor_id: Id | null;
  proveedor_nombre: string | null;
  precio_compra: number;
};

/** Editar un producto (sección Inventario). Sin imagen se conserva la actual. */
export type ProductoEditado = {
  nombre: string;
  marca: string;
  peso: string | null;
  valor_venta: number | null;
  proveedores: { proveedor_id: Id | null; precio_compra: number | null }[];
  imagen: string | null;
};

/** Motivos de un ajuste de existencia (backend/reglas/inventario.py, MOTIVOS_AJUSTE). */
export type MotivoAjuste = "conteo" | "danado" | "correccion" | "otro";

export type AjusteNuevo = {
  existencia: number | null;
  motivo: MotivoAjuste | null;
  nota: string | null;
};

export type Ajuste = {
  id: Id;
  existencia_anterior: number;
  existencia_nueva: number;
  motivo: MotivoAjuste;
  motivo_texto: string;
  nota: string | null;
  usuario_nombre: string | null;
  creado_en: string;
};

export type ProductoNuevo = {
  nombre: string;
  marca: string;
  peso: string | null;
  precio_compra: number | null;
  valor_venta: number | null;
  existencia: number | null;
  proveedor_id: Id | null;
  /** Imagen como data URL (data:image/png;base64,...). */
  imagen: string | null;
};

export type Proveedor = { id: Id; nombre: string };

// --- HU06 · Proveedores -----------------------------------------------------------------

/** Un producto que ofrece el proveedor y a qué precio se le compra. */
export type ProductoOfrecido = { producto_id: Id; precio_compra: number | null };

/** Registrar o editar un proveedor (HU06). Los productos son opcionales. */
export type ProveedorNuevo = { nombre: string; telefono: string; productos: ProductoOfrecido[] };

export type ProveedorEnLista = {
  id: Id;
  nombre: string;
  telefono: string;
  /** Cuántos productos ofrece. */
  productos: number;
};

export type ProveedorDetalle = {
  id: Id;
  nombre: string;
  telefono: string;
  productos: {
    producto_id: Id;
    nombre: string;
    marca: string;
    peso: string | null;
    precio_compra: number;
    activo: boolean;
  }[];
};

export type ClienteResumen = Pick<Cliente, "id" | "nombre" | "telefono">;

export type PedidoNuevo = {
  cliente_id: Id | null;
  modalidad_pago: ModalidadPago | null;
  lineas: { producto_id: Id; cantidad: number | null }[];
  modalidad_entrega: ModalidadEntrega | null;
  direccion_entrega: string | null;
  fecha_entrega_acordada: string | null;
  /** HU04: solo crédito desde $100.000; `null` lo deja en «Cuota inicial por fijar». */
  cuota_inicial?: number | null;
};

export type Pedido = {
  id: Id;
  cliente: ClienteResumen;
  modalidad_pago: ModalidadPago;
  estado: EstadoPedido;
  estado_pago: EstadoPago | null;
  total: number;
  /** RN01: crédito desde $100.000. Lo decide el backend (HU03). */
  requiere_cuota_inicial: boolean;
  /** HU02: algún producto no alcanzaba con la existencia al guardar el pedido. */
  requiere_compra: boolean;
  /**
   * HU05: por qué la compra aún no se autoriza (espera la cuota inicial) o qué productos sin
   * proveedor hay que comprar a mano. `null` si no hay nada que avisar.
   */
  aviso_compra?: string | null;
  modalidad_entrega: ModalidadEntrega | null;
  direccion_entrega: string | null;
  fecha_entrega_acordada: string | null;
  creado_en: string;
  /** HU04: `null` mientras no se fije. */
  cuota_inicial: number | null;
  /** HU08: envío, repartidor, despacho y entrega. */
  costo_envio?: number | null;
  repartidor_nombre?: string | null;
  repartidor_telefono?: string | null;
  despachado_en?: string | null;
  entregado_en?: string | null;
  lineas: {
    producto_id: Id;
    nombre: string;
    marca: string;
    peso: string | null;
    cantidad: number;
    valor_unitario: number;
    subtotal: number;
    /** HU02: lo verificado al guardar. `null` en pedidos anteriores a HU02 y en cartera. */
    existencia_al_registrar?: number | null;
    disponible?: boolean | null;
    faltantes?: number | null;
  }[];
};

/** Pedido en armado que se manda a calcular (HU03). No se guarda. */
export type PedidoParaCalcular = {
  lineas: { producto_id: Id; cantidad: number }[];
  modalidad_pago: ModalidadPago | null;
};

/** Total, cuota inicial (HU03, RN01) y existencias (HU02) calculados por el backend. */
export type CalculoPedido = {
  lineas: {
    producto_id: Id;
    cantidad: number;
    valor_unitario: number;
    subtotal: number;
    /** Existencia actual del producto, si alcanza y cuántas unidades faltan (HU02). */
    existencia: number;
    disponible: boolean;
    faltantes: number;
  }[];
  total: number;
  /** `null` mientras no se haya elegido la modalidad de pago. */
  requiere_cuota_inicial: boolean | null;
  requiere_compra: boolean;
};

export type PedidoEnLista = {
  id: Id;
  cliente: ClienteResumen;
  modalidad_pago: ModalidadPago;
  estado: EstadoPedido;
  estado_pago: EstadoPago | null;
  total: number;
  requiere_compra: boolean;
  /** HU05: igual que en `Pedido`. */
  aviso_compra?: string | null;
  /** HU05: autorizado con productos sin proveedor (la compra se registra a mano). */
  compra_sin_proveedor?: boolean;
  cantidad_productos: number;
  creado_en: string;
  /** HU04: `null` mientras no se fije. */
  cuota_inicial: number | null;
  /** HU08: cumple pago, existencias de hoy y condiciones de entrega; solo falta despacharlo. */
  listo_para_despachar: boolean;
  /** HU09: lo que se paga de contado (total + envío del cliente); `null` si no está pendiente. */
  valor_pago_contado?: number | null;
};

// --- HU04 · Cuota inicial ---------------------------------------------------------------

/** RN04: efectivo o transferencia (Bancolombia o Nequi). */
export type MedioDePago = "efectivo" | "transferencia_bancolombia" | "transferencia_nequi";

export const MEDIO_DE_PAGO_LABEL: Record<MedioDePago, string> = {
  efectivo: "Efectivo",
  transferencia_bancolombia: "Bancolombia",
  transferencia_nequi: "Nequi",
};

/** Pago de la cuota inicial: único y por su valor completo (HU04 E3 a E5). */
export type PagoCuotaNuevo = {
  valor: number | null;
  /** AAAA-MM-DD, hoy o antes. */
  fecha: string;
  medio: MedioDePago | null;
  /** Obligatorio si el medio es una transferencia (RN04). */
  comprobante: string | null;
};

export type PagoCuota = {
  pedido: Pedido;
  pago: {
    id: Id;
    pedido_id: Id;
    tipo: string;
    valor: number;
    fecha: string;
    medio: MedioDePago;
    comprobante: string | null;
  };
  /** Saldo con el que nació la deuda (HU10); 0 si la cuota cubrió todo el pedido. */
  saldo_deuda: number;
};

/** HU09 E2, E3: pago de contado, único y por el valor exacto (mismos campos que la cuota). */
export type PagoContadoNuevo = PagoCuotaNuevo;

export type PagoContado = Omit<PagoCuota, "saldo_deuda">;

// --- HU08 · Despacho y entrega ---------------------------------------------------------

/** Condiciones de entrega y repartidor que guarda la Dueña antes de despachar. */
export type EntregaNueva = {
  modalidad_entrega: ModalidadEntrega | null;
  fecha_entrega_acordada: string | null;
  direccion_entrega: string | null;
  costo_envio: number | null;
  repartidor_nombre: string | null;
  repartidor_telefono: string | null;
};

/** La revisión antes de despachar (HU08 E1–E5). La decide el backend. */
export type VerificacionDespacho = {
  pedido_id: Id;
  estado: EstadoPedido;
  modalidad_entrega: ModalidadEntrega | null;
  accion: "despachar" | "listo_para_recoger" | "entregar" | null;
  puede_despachar: boolean;
  pago_pendiente: string | null;
  faltantes: { producto_id: Id; nombre: string; cantidad: number; existencia: number; faltan: number }[];
  condiciones_faltantes: { campo: string; mensaje: string }[];
  costo_envio: number | null;
  /** RN03: lo que se le suma al pedido del cliente por el envío. */
  envio_cliente: number;
  unidades: number;
};

// --- HU07 · Compras al proveedor y llegada de productos -------------------------------

/** Valores de compras.estado (docs/arquitectura.md, "Compras y llegada de productos"). */
export type EstadoCompra = "por_recibir" | "recibida" | "recibida_con_novedades";

/** Un producto de una compra. Lo recibido, aprobado, rechazado y faltante es null mientras la
 * compra está por recibir; faltantes = compradas − recibidas, rechazadas = recibidas − aprobadas. */
export type LineaCompra = {
  producto_id: Id;
  nombre: string;
  marca: string;
  peso: string | null;
  imagen_url: string;
  cantidad_comprada: number;
  precio_compra: number;
  subtotal: number;
  cantidad_recibida: number | null;
  cantidad_aprobada: number | null;
  cantidad_rechazada: number | null;
  cantidad_faltante: number | null;
  observaciones: string | null;
};

/** Compra al proveedor. Los totales los calcula el backend. */
export type Compra = {
  id: Id;
  proveedor: Proveedor;
  pedido_id: Id | null;
  estado: EstadoCompra;
  creada_en: string;
  registrada_por: string | null;
  recibida_en: string | null;
  recibida_por: string | null;
  total: number;
  unidades_compradas: number;
  unidades_aprobadas: number | null;
  unidades_rechazadas: number | null;
  unidades_faltantes: number | null;
  lineas: LineaCompra[];
};

export type CompraNueva = {
  proveedor_id: Id | null;
  lineas: { producto_id: Id; cantidad_comprada: number | null; precio_compra: number | null }[];
};

/** La llegada de una compra: una línea por cada producto, en el orden de la compra. */
export type LlegadaNueva = {
  lineas: {
    producto_id: Id;
    cantidad_recibida: number | null;
    cantidad_aprobada: number | null;
    observaciones: string | null;
  }[];
};

// --- HU10 · Cartera -------------------------------------------------------------------

export type EstadoDeuda = "abierta" | "cerrada";

/** Una deuda en la tabla de Cartera. */
export type DeudaEnLista = {
  id: Id;
  cliente: ClienteResumen;
  pedido_id: Id;
  pedido_estado: EstadoPedido;
  creada_en: string;
  valor_total: number;
  saldo: number;
  estado: EstadoDeuda;
};

/** Una deuda con su pedido y productos: saldo = valor_total + costo_envio − cuota_inicial. */
/** Un cliente de la lista de deudores (HU13): la suma de sus deudas abiertas. La arma el backend. */
export type Deudor = {
  cliente: ClienteResumen;
  direccion_trabajo: string;
  numero_local: string | null;
  saldo: number;
  deudas: number;
};

export type Deuda = Omit<DeudaEnLista, "cliente"> & {
  cuota_inicial: number;
  costo_envio: number;
  productos: Pedido["lineas"];
};

/** Deudas de un cliente (la más antigua primero) y su saldo total. Lo usa HU11. */
export type DeudasCliente = {
  cliente: ClienteResumen;
  saldo_total: number;
  deudas: Deuda[];
};

// --- HU11 · Estado de cuenta ----------------------------------------------------------

/** sin_movimientos (E4), al_dia (E3) o con_saldo (E1). La decide el backend. */
export type SituacionEstadoCuenta = "sin_movimientos" | "al_dia" | "con_saldo";

/** Un abono a una deuda. Llegan con HU14; mientras tanto la lista viene vacía. */
export type MedioPago = "efectivo" | "transferencia_bancolombia" | "transferencia_nequi";

/** Un abono a una deuda (HU14). */
export type Abono = {
  id: Id;
  valor: number;
  fecha: string;
  medio: MedioPago;
  comprobante: string | null;
};

export type AbonoNuevo = {
  valor: number | null;
  medio: MedioPago | null;
  comprobante: string | null;
};

/** Respuesta al registrar un abono: cómo quedó la deuda (HU14 E1, E3). */
export type AbonoRegistrado = {
  abono: Abono;
  deuda_id: Id;
  pedido_id: Id;
  saldo_anterior: number;
  saldo: number;
  saldada: boolean;
  /** HU16 (RN08): el abono cerró la deuda, cerró el pedido (si ya estaba entregado) y lo que el
   * cliente sigue debiendo en sus otras deudas abiertas. */
  deuda_cerrada: boolean;
  pedido_cerrado: boolean;
  saldo_cliente: number;
};

/** Una compra a crédito: valor_compra = valor_total + costo_envio;
 * saldo = valor_compra − cuota_inicial − abonos. */
export type CompraEstadoCuenta = {
  deuda_id: Id;
  pedido_id: Id;
  fecha_compra: string;
  productos: Pedido["lineas"];
  valor_total: number;
  costo_envio: number;
  valor_compra: number;
  cuota_inicial: number;
  abonos: Abono[];
  saldo: number;
  estado: EstadoDeuda;
  /** HU16 E6: cuándo se cerró la deuda (null si sigue abierta). */
  cerrada_en: string | null;
};

/** Estado de cuenta de un cliente: compras por fecha (la más antigua primero) y saldo. */
/** HU15: una compra (cargo), la cuota inicial o un abono, con el saldo justo después (RN07). */
export type MovimientoEstadoCuenta = {
  fecha: string;
  tipo: "compra" | "cuota_inicial" | "abono" | "compra_contado" | "pago_contado";
  pedido_id: Id;
  /** null en los pedidos de contado (no generan deuda). */
  deuda_id: Id | null;
  cargo: number;
  abono: number;
  saldo: number;
  medio: string | null;
};

/** Un pedido registrado que aún no suma al saldo (decisión de Sergio, 17 dic 2026). */
export type PedidoEnCurso = {
  pedido_id: Id;
  fecha: string;
  modalidad_pago: "contado" | "credito";
  estado: string;
  estado_pago: string | null;
  /** Total + envío a cargo del cliente (RN03). */
  valor: number;
  productos: Pedido["lineas"];
};

export type EstadoCuenta = {
  cliente: ClienteResumen;
  fecha_consulta: string;
  situacion: SituacionEstadoCuenta;
  saldo_total: number;
  compras: CompraEstadoCuenta[];
  /** HU15: todos los movimientos por fecha, el más antiguo primero. */
  movimientos: MovimientoEstadoCuenta[];
  /** Pedidos de contado del cliente (pagados o no). Decisión de Sergio, 17 dic 2026. */
  pedidos_contado: number;
  /** Pedidos que aún no mueven el saldo: contado sin pagar o crédito sin deuda todavía. */
  pedidos_en_curso: PedidoEnCurso[];
  /** HU12 E3: el último estado de cuenta enviado por WhatsApp (los fallidos no cuentan). */
  ultimo_envio?: UltimoEnvio | null;
};

// --- HU12 · Envío del estado de cuenta por WhatsApp -------------------------------------

/** Estado que avisa Meta: enviado, entregado, leído o fallido. */
export type EstadoEntrega = "sent" | "delivered" | "read" | "failed";

export type UltimoEnvio = { fecha: string; estado_entrega: EstadoEntrega; simulado: boolean };

/** Un envío del historial. `simulado`: modo de prueba, al cliente no le llegó nada. */
export type Envio = {
  id: Id;
  cliente: ClienteResumen;
  fecha: string;
  saldo_enviado: number;
  tipo: "quincenal" | "individual";
  estado_entrega: EstadoEntrega;
  simulado: boolean;
  error: string | null;
};

export type ClienteOmitido = {
  cliente: ClienteResumen;
  saldo: number;
  motivo: "no_acepta_whatsapp" | "ya_enviado";
};

export type ResultadoQuincena = {
  modo_prueba: boolean;
  enviados: Envio[];
  fallidos: Envio[];
  omitidos: ClienteOmitido[];
};

export type ResumenEnvios = {
  modo_prueba: boolean;
  /** AAAA-MM-DD: el día de cobro más reciente (15 o último del mes). */
  dia_de_cobro: string;
  envio_quincenal_pendiente: boolean;
  ultimo_envio_quincenal: string | null;
  por_enviar: number;
  no_aceptan: ClienteOmitido[];
  envios: Envio[];
};

/** Configuración (solo Administrador). Los secretos nunca llegan: solo si están configurados. */
export type EstadoWhatsApp = {
  configurado: boolean;
  modo_prueba: boolean;
  /** El interruptor guardado en Configuración. */
  modo_prueba_guardado: boolean;
  /** WHATSAPP_TEST_MODE en Vercel: fuerza el modo de prueba. */
  modo_prueba_entorno: boolean;
  phone_number_id: string;
  business_account_id: string;
  app_id: string;
  api_version: string;
  webhook_ruta: string;
  token_configurado: boolean;
  /** Últimos 4 caracteres del token, para reconocerlo. */
  token_final: string;
  app_secret_configurado: boolean;
  verify_token_configurado: boolean;
  /** De dónde sale cada dato: "app" (Configuración), "entorno" (Vercel) o "" (falta). */
  origen: Record<string, "app" | "entorno" | "">;
  actualizado_en: string | null;
  envios_fallidos_15_dias: number;
  ultimo_evento_webhook: string | null;
  /** Proveedor vigente: Cloud API de Meta o UltraMsg (se alterna en Configuración). */
  proveedor: ProveedorWhatsApp;
  /** "app" si se eligió en Configuración, "entorno" si sale de WHATSAPP_PROVIDER. */
  proveedor_origen: "app" | "entorno" | "";
  ultramsg_instance_id: string;
  ultramsg_token_configurado: boolean;
  /** Últimos 4 caracteres del token de UltraMsg. */
  ultramsg_token_final: string;
};

export type ProveedorWhatsApp = "cloud_api" | "ultramsg";

/** Lo que escribe el Administrador. Los secretos en blanco conservan el valor guardado. */
export type ConexionWhatsAppNueva = {
  phone_number_id: string;
  business_account_id: string;
  app_id: string;
  api_version: string;
  access_token: string;
  app_secret: string;
  verify_token: string;
  modo_prueba: boolean;
  proveedor: ProveedorWhatsApp;
  ultramsg_instance_id: string;
  ultramsg_token: string;
};

export type SecretoWhatsApp = "access_token" | "app_secret" | "verify_token" | "ultramsg_token";

export type PlantillaWhatsApp = {
  nombre: string;
  cuando: string;
  categoria: string;
  idioma: string;
  encabezado_documento: boolean;
  cuerpo: string;
  pie: string;
  variables: { numero: number; dato: string; ejemplo: string }[];
  vista_previa: string;
};

/** Un archivo descargado de la API, con el nombre que propone el backend. */
export type Archivo = { contenido: Blob; nombre: string };

async function requestArchivo(path: string, nombrePorDefecto: string): Promise<Archivo> {
  const response = await fetch(`/api${path}`, { credentials: "same-origin" });
  if (!response.ok) {
    let message = `La API respondió ${response.status}`;
    try {
      const body = (await response.json()) as { detail?: unknown };
      if (typeof body.detail === "string") message = body.detail;
    } catch {
      // Not JSON: keep the generic message.
    }
    throw new ApiError(response.status, message);
  }
  const disposicion = response.headers.get("Content-Disposition") ?? "";
  const nombre = /filename="([^"]+)"/.exec(disposicion)?.[1] ?? nombrePorDefecto;
  return { contenido: await response.blob(), nombre };
}

// --- Demostración del sprint 1 (solo Administrador; no es una HU) -----------------------

export type EstadoDemo = { cargada: boolean; clientes: ClienteResumen[] };
export type DemoCargada = {
  clientes: ClienteResumen[];
  pedidos: number;
  deudas: number;
  escenarios: string[];
};
export type DemoBorrada = { clientes: number; pedidos: number; deudas: number; productos: number };

function postJson<T>(path: string, body: unknown, method: "POST" | "PUT" = "POST"): Promise<T> {
  return request<T>(path, {
    method,
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
}

// --- Inicio por rol (docs/diseno.md, "Paneles por rol") -------------------------------

/** Lo que el Inicio de cada rol necesita. Los conteos y saldos los calcula el backend. */
export type PedidoPorEntregar = {
  id: Id;
  cliente: ClienteResumen;
  estado: EstadoPedido;
  fecha_entrega_acordada: string | null;
  repartidor_nombre: string | null;
};

export type Inicio = {
  cartera_por_cobrar: number;
  clientes_con_saldo: number;
  pedidos_en_curso: number;
  productos_agotados: number;
  cuota_inicial_por_fijar: number;
  esperando_cuota_inicial: number;
  contado_sin_pagar: number;
  /** HU02/HU05: pedidos con faltantes cuya compra aún no se autoriza. */
  requieren_compra: number;
  /** HU05: pedidos autorizados con productos sin proveedor. */
  autorizados_sin_proveedor?: number;
  /** HU07: compras al proveedor que aún no llegan a la bodega. */
  compras_por_recibir: number;
  agotados: { id: Id; nombre: string; marca: string }[];
  /** HU08: pedidos que ya pueden salir, en camino y listos para recoger. */
  listos_para_despachar: number;
  en_camino: PedidoPorEntregar[];
  listos_para_recoger: PedidoPorEntregar[];
  mayor_saldo: { cliente: ClienteResumen; saldo: number; deudas: number }[];
  /** Deudas abiertas sin abonar hace más de 30 días (desde el último abono o la creación). */
  deudas_antiguas: number;
  deudas_antiguas_lista: {
    id: Id;
    cliente: ClienteResumen;
    pedido_id: Id;
    saldo: number;
    creada_en: string;
    ultimo_abono_en: string | null;
    dias: number;
  }[];
  /** Abonos de la quincena en curso (HU14): suma, cantidad y desde cuándo. */
  abonos_quincena: number;
  abonos_quincena_cantidad: number;
  quincena_desde: string;
  /** Deudas que llegaron a $0 y se cerraron solas en la quincena en curso (HU16). */
  deudas_cerradas_quincena: number;
  /** HU12: el envío de la quincena por WhatsApp está pendiente, y a cuántos clientes falta. */
  envio_quincenal_pendiente?: boolean;
  clientes_por_enviar?: number;
  /** HU12: envíos fallidos de los últimos 15 días (Administrador). */
  envios_fallidos?: number;
};

export const api = {
  health: (init?: RequestInit) => request<Health>("/health", init),
  inicio: (init?: RequestInit) => request<Inicio>("/inicio", init),
  me: (init?: RequestInit) => request<CurrentUser>("/me", init),
  login: (document: string, password: string) =>
    request<CurrentUser>("/auth/login", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ document, password }),
    }),
  changePassword: (currentPassword: string, newPassword: string) =>
    request<CurrentUser>("/auth/password", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        current_password: currentPassword,
        new_password: newPassword,
      }),
    }),
  logout: () => request<void>("/auth/logout", { method: "POST" }),

  buscarCliente: (telefono: string, init?: RequestInit) =>
    request<Cliente>(`/clientes?telefono=${encodeURIComponent(telefono)}`, init),
  registrarCliente: (datos: ClienteNuevo) => postJson<Cliente>("/clientes", datos),
  /** Sección Clientes: todos los clientes por nombre, con su saldo pendiente. */
  clientes: (init?: RequestInit) => request<ClienteEnLista[]>("/clientes/lista", init),
  actualizarCliente: (id: Id, datos: ClienteNuevo) =>
    postJson<Cliente>(`/clientes/${encodeURIComponent(id)}`, datos, "PUT"),
  buscarProductos: (texto: string, init?: RequestInit) =>
    request<Producto[]>(`/productos?q=${encodeURIComponent(texto)}`, init),
  /** Sección Inventario (HU02 E3, E4): todos los productos, activos e inactivos. */
  inventario: (texto: string, init?: RequestInit) => {
    const params = new URLSearchParams({ q: texto, limite: "500", activos: "todos" });
    return request<Producto[]>(`/productos?${params.toString()}`, init);
  },
  producto: (id: Id, init?: RequestInit) =>
    request<Producto>(`/productos/${encodeURIComponent(id)}`, init),
  registrarProducto: (datos: ProductoNuevo) => postJson<Producto>("/productos", datos),
  editarProducto: (id: Id, datos: ProductoEditado) =>
    request<Producto>(`/productos/${encodeURIComponent(id)}`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(datos),
    }),
  desactivarProducto: (id: Id) =>
    postJson<Producto>(`/productos/${encodeURIComponent(id)}/desactivar`, {}),
  activarProducto: (id: Id) =>
    postJson<Producto>(`/productos/${encodeURIComponent(id)}/activar`, {}),
  ajustes: (id: Id, init?: RequestInit) =>
    request<Ajuste[]>(`/productos/${encodeURIComponent(id)}/ajustes`, init),
  ajustarExistencia: (id: Id, datos: AjusteNuevo) =>
    postJson<Producto>(`/productos/${encodeURIComponent(id)}/ajustes`, datos),
  proveedores: (init?: RequestInit) => request<Proveedor[]>("/proveedores", init),
  /** HU06: todos los proveedores por nombre, con cuántos productos ofrecen. */
  listaProveedores: (init?: RequestInit) =>
    request<ProveedorEnLista[]>("/proveedores/lista", init),
  proveedor: (id: Id, init?: RequestInit) =>
    request<ProveedorDetalle>(`/proveedores/${encodeURIComponent(id)}`, init),
  registrarProveedor: (datos: ProveedorNuevo) =>
    postJson<ProveedorDetalle>("/proveedores", datos),
  editarProveedor: (id: Id, datos: ProveedorNuevo) =>
    postJson<ProveedorDetalle>(`/proveedores/${encodeURIComponent(id)}`, datos, "PUT"),
  /** Pedidos, el más reciente primero. Con `clienteId`, solo los de ese cliente (sección Clientes). */
  pedidos: (init?: RequestInit, clienteId?: Id) =>
    request<PedidoEnLista[]>(
      clienteId ? `/pedidos?cliente_id=${encodeURIComponent(clienteId)}` : "/pedidos",
      init,
    ),
  registrarPedido: (datos: PedidoNuevo) => postJson<Pedido>("/pedidos", datos),
  /** HU04 E1, E2: fija o corrige la cuota inicial antes de pagarla. */
  fijarCuotaInicial: (pedidoId: Id, cuota: number | null) =>
    postJson<Pedido>(
      `/pedidos/${encodeURIComponent(pedidoId)}/cuota-inicial`,
      { cuota_inicial: cuota },
      "PUT",
    ),
  /** HU04 E3 a E5: pago único de la cuota; el pedido pasa a Cuota Inicial Abonada. */
  registrarPagoCuota: (pedidoId: Id, datos: PagoCuotaNuevo) =>
    postJson<PagoCuota>(`/pedidos/${encodeURIComponent(pedidoId)}/pago-cuota-inicial`, datos),
  /** HU09 E2, E3: pago de contado; el pedido pasa a Pagado. */
  registrarPagoContado: (pedidoId: Id, datos: PagoContadoNuevo) =>
    postJson<PagoContado>(`/pedidos/${encodeURIComponent(pedidoId)}/pago-contado`, datos),
  pedido: (id: Id, init?: RequestInit) => request<Pedido>(`/pedidos/${encodeURIComponent(id)}`, init),
  verificarDespacho: (id: Id, init?: RequestInit) =>
    request<VerificacionDespacho>(`/pedidos/${encodeURIComponent(id)}/despacho`, init),
  guardarEntrega: (id: Id, datos: EntregaNueva) =>
    postJson<Pedido>(`/pedidos/${encodeURIComponent(id)}/entrega`, datos, "PUT"),
  despachar: (id: Id) => postJson<Pedido>(`/pedidos/${encodeURIComponent(id)}/despachar`, {}),
  entregar: (id: Id) => postJson<Pedido>(`/pedidos/${encodeURIComponent(id)}/entregar`, {}),
  calcularPedido: (datos: PedidoParaCalcular, init?: RequestInit) =>
    request<CalculoPedido>("/pedidos/calculo", {
      ...init,
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(datos),
    }),

  /** HU07: compras al proveedor, la más reciente primero (hasta 200). */
  compras: (init?: RequestInit) => request<Compra[]>("/compras", init),
  compra: (id: Id, init?: RequestInit) =>
    request<Compra>(`/compras/${encodeURIComponent(id)}`, init),
  registrarCompra: (datos: CompraNueva) => postJson<Compra>("/compras", datos),
  registrarLlegada: (id: Id, datos: LlegadaNueva) =>
    postJson<Compra>(`/compras/${encodeURIComponent(id)}/llegada`, datos),

  deudas: (estado?: EstadoDeuda, init?: RequestInit) =>
    request<DeudaEnLista[]>(estado ? `/deudas?estado=${estado}` : "/deudas", init),
  deudores: (init?: RequestInit) => request<Deudor[]>("/deudores", init),
  deudasCliente: (clienteId: Id, init?: RequestInit) =>
    request<DeudasCliente>(`/clientes/${encodeURIComponent(clienteId)}/deudas`, init),

  buscarClientes: (texto: string, init?: RequestInit) =>
    request<ClienteResumen[]>(`/clientes/buscar?q=${encodeURIComponent(texto)}`, init),
  estadoDeCuenta: (clienteId: Id, init?: RequestInit) =>
    request<EstadoCuenta>(`/clientes/${encodeURIComponent(clienteId)}/estado-de-cuenta`, init),
  estadoDemo: (init?: RequestInit) => request<EstadoDemo>("/demo/sprint1", init),
  cargarDemo: () => request<DemoCargada>("/demo/sprint1", { method: "POST" }),
  borrarDemo: () => request<DemoBorrada>("/demo/sprint1", { method: "DELETE" }),
  registrarAbono: (deudaId: Id, datos: AbonoNuevo) =>
    postJson<AbonoRegistrado>(`/deudas/${encodeURIComponent(String(deudaId))}/abonos`, datos),
  /** HU12: quincena actual, clientes por enviar y el historial de envíos. */
  envios: (init?: RequestInit) => request<ResumenEnvios>("/envios", init),
  /** HU12 E1: estado de cuenta a todos los clientes con saldo que aceptan WhatsApp. */
  enviarQuincena: () => postJson<ResultadoQuincena>("/envios/quincena", {}),
  /** HU12 E2: estado de cuenta a un solo cliente. */
  enviarEstadoCuenta: (clienteId: Id) =>
    postJson<Envio>(`/clientes/${encodeURIComponent(clienteId)}/envio-estado-de-cuenta`, {}),
  estadoWhatsApp: (init?: RequestInit) => request<EstadoWhatsApp>("/whatsapp/estado", init),
  guardarWhatsApp: (datos: ConexionWhatsAppNueva) =>
    postJson<EstadoWhatsApp>("/whatsapp/configuracion", datos, "PUT"),
  borrarSecretoWhatsApp: (campo: SecretoWhatsApp) =>
    request<EstadoWhatsApp>(`/whatsapp/configuracion/${campo}`, { method: "DELETE" }),
  probarWhatsApp: () => postJson<{ numero: string }>("/whatsapp/probar", {}),
  plantillasWhatsApp: (init?: RequestInit) =>
    request<PlantillaWhatsApp[]>("/whatsapp/plantillas", init),
  estadoDeCuentaPdf: (clienteId: Id) =>
    requestArchivo(
      `/clientes/${encodeURIComponent(clienteId)}/estado-de-cuenta.pdf`,
      "estado-de-cuenta.pdf",
    ),
};
