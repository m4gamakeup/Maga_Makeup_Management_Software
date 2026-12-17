# Arquitectura

Decisión de stack: [decisiones/0001-stack.md](decisiones/0001-stack.md). Contexto del negocio: [CONTEXTO.md](CONTEXTO.md).

## Vista general

```
                     Un solo proyecto de Vercel
 ┌──────────────────────────────────────────────────────────────────┐
 │                                                                  │
 │  Navegador ──▶ Next.js (src/)  ──fetch /api/* + cookie──▶ FastAPI │
 │   Dueña /       páginas, formularios,                (api/index.py│
 │   Contador      pantalla de inicio de sesión          + backend/) │
 │                                                          │       │
 └──────────────────────────────────────────────────────────┼───────┘
                                                            │ SQL (SQLAlchemy + psycopg)
                                                            ▼
                                                     Supabase Postgres
                                                     (migraciones en supabase/migrations)
```

- **Next.js** solo pinta pantallas y llama a la API. No usa supabase-js.
- **FastAPI** tiene toda la lógica: valida, aplica las reglas de negocio y escribe en la base de datos. También maneja el inicio de sesión ([ADR 0003](decisiones/0003-login-propio.md)): verifica en cada petición el JWT de la cookie de sesión y lee el rol (`admin`, `duena` o `contador`) de la tabla `users`.
- **Postgres** guarda los datos. RLS está activo en todas las tablas y sin políticas para `anon`, de modo que nadie puede leer datos de negocio con la llave pública; el backend entra con su propia conexión.

### Enrutamiento

| Entorno | `/` y páginas | `/api/*` |
| --- | --- | --- |
| Local | `next dev` en `:3000` | `next.config.ts` reescribe a `http://127.0.0.1:8000/api/*` (uvicorn) |
| Vercel | Next.js | `vercel.json` envía `/api/(.*)` a la función Python `api/index.py` |

Por eso **todas** las rutas de FastAPI empiezan con `/api` y Next.js no define rutas propias bajo `/api`. Validado en Vercel el 29 nov 2026: `/` sirve Next.js y `/api/health` y `/api/docs` llegan a FastAPI (`x-matched-path: /api/index`).

### Despliegue en Vercel

- Proyecto `maga-makeup` (equipo de Sergio), conectado al repositorio. Producción sale de `main` y cada PR tiene su preview.
- Framework **Next.js** (fijado en `vercel.json`). Vercel detecta `api/index.py` como función Python e instala sus dependencias desde `pyproject.toml` (Python 3.12, por `requires-python`).
- `api/index.py` solo importa `app` de `backend.main`; todo el código del backend vive en `backend/`.
- Las variables de entorno se cargan en *Project Settings → Environment Variables* (ver la tabla de abajo). Por ahora no hace falta ninguna: se agregan cuando llegue Supabase.

## Estructura de carpetas

```
.
├── api/
│   └── index.py              # Punto de entrada para Vercel: expone `app` de backend.main
├── backend/                  # Paquete Python (FastAPI)
│   ├── main.py               # Crea la app, CORS, incluye routers con prefijo /api
│   ├── config.py             # Variables de entorno (pydantic-settings)
│   ├── db.py                 # Engine y sesión de SQLAlchemy
│   ├── auth.py               # Sesión propia (ADR 0003): JWT en cookie y rol
│   ├── modelos/              # Tablas mapeadas con SQLAlchemy
│   ├── schemas/              # Entradas y salidas Pydantic por módulo
│   ├── reglas/               # Reglas de negocio puras (sin base de datos)
│   │   ├── constantes.py
│   │   ├── pedido.py         # total, cuota inicial (RN01)
│   │   ├── inventario.py     # disponibilidad y faltantes
│   │   ├── envio.py          # RN02, RN03 (quién paga el envío)
│   │   └── cartera.py        # generar deuda (HU10), estado de cuenta (HU11); abonos en abonos.py (HU14)
│   ├── servicios/            # Casos de uso: reglas + base de datos en una transacción
│   ├── whatsapp/             # Cloud API de Meta: cliente, plantillas, webhook (ADR 0002)
│   ├── routers/              # Endpoints por módulo
│   │   ├── clientes.py  pedidos.py  inventario.py  proveedores.py
│   │   ├── compras.py   despacho.py  cartera.py   estados_cuenta.py
│   └── tests/
│       ├── reglas/           # pruebas unitarias por HU y escenario
│       └── api/              # pruebas de endpoints
├── src/                      # Next.js
│   ├── app/
│   │   ├── login/
│   │   └── (panel)/          # rutas protegidas
│   │       ├── pedidos/  clientes/  inventario/  proveedores/
│   │       ├── compras/  despacho/  cartera/
│   ├── components/
│   │   └── ui/               # componentes shadcn/ui (compartidos)
│   └── lib/
│       ├── api.ts            # cliente de la API con el token de sesión
│       ├── formato.ts        # formato de pesos y fechas
├── supabase/
│   ├── migrations/           # SQL versionado (única forma de cambiar el esquema)
│   └── seed.sql              # datos ficticios para desarrollo
├── docs/
├── next.config.ts  package.json  pyproject.toml  uv.lock  vercel.json
└── .env.example
```

## Modelo de datos (propuesta inicial)

Cada HU crea las tablas que necesita en su migración. Esta es la forma acordada para que no choquen. Dinero en `bigint` (pesos), fechas en `timestamptz`.

**Ids enteros ([ADR 0004](decisiones/0004-ids-enteros.md)).** Toda tabla con id usa `id bigint generated by default as identity primary key`: 1, 2, 3... Las llaves foráneas son `bigint`. Nunca UUID. El id de un pedido es su número (#1, #2...). La migración `20261203003000_integer_ids.sql` convirtió las tablas que nacieron con UUID conservando todas las relaciones. `pagos` y `envios_estado_cuenta` existen en la base de producción (aplicadas el 1 dic desde commits directos a `main` que luego se revirtieron) pero no tienen migración en `main`; esa migración también las convierte si existen.

**Las migraciones se aplican solas en cada despliegue de producción.** `pnpm build` corre primero `scripts/migrate.mjs`, que aplica a `DATABASE_URL` las migraciones de `supabase/migrations/` que falten, cada una en su transacción, y las registra en `supabase_migrations.schema_migrations` (la misma tabla de la CLI de Supabase). Si una falla, el build falla y el despliegue no sale. Los builds de preview y los locales no migran, para que un PR sin fusionar no cambie la base de producción. A mano: `pnpm db:migrate` (usa la `DATABASE_URL` de `.env.local`).

**En local la base es un Postgres 17 en Docker** (`compose.yaml`, `pnpm db:up`), no Supabase: el login es propio (ADR 0003) y las imágenes caen a `IMAGENES_DIR`, así que no hace falta nada más. `pnpm db:reset` borra la base local, crea lo mínimo de Supabase que usan las migraciones (`scripts/local-db/supabase-stub.sql`, hoy solo `storage.buckets`), aplica las migraciones con el mismo `scripts/migrate.mjs` de producción y carga `supabase/seed.sql`. Se niega a correr si `DATABASE_URL` no apunta a esta máquina. Si una migración nueva usa otro objeto propio de Supabase (roles `anon`/`authenticated`, `auth.*`, extensiones), agrégalo al stub en el mismo PR.

| Tabla | Columnas principales | HU |
| --- | --- | --- |
| `users` | `id`, `document` (único, solo números, 5–12 dígitos), `name`, `role` (`admin` \| `duena` \| `contador`), `password_hash` (Argon2id), `must_change_password`, `is_active`, `failed_attempts`, `locked_until`, `created_at` | SETUP |
| `clientes` | `id`, `nombre`, `telefono` (único, obligatorio, 10 dígitos que empiezan por 3), `direccion_trabajo` (obligatoria, incluye el centro comercial), `direccion_residencia` (obligatoria), `numero_local` (opcional), `acepta_whatsapp` (falso por defecto), `creado_en` | HU01, HU13 |
| `productos` | `id`, `nombre`, `marca`, `peso` (texto opcional, "30 ml"), `precio_compra` (precio de referencia: el **más alto** de `producto_proveedores`, > 0; lo mantiene el backend), `valor_venta` (> 0), `existencia` (≥ 0), `activo` (false: desactivado, no sale en Nuevo pedido), `imagen_ruta` (bucket privado `productos` de Supabase Storage), `creado_en`. Único por nombre + marca + peso sin importar mayúsculas | HU01, HU02, HU07, Inventario |
| `proveedores` | `id`, `nombre`, `telefono` (único), `creado_en`. HU01 crea la tabla para el proveedor opcional del producto; HU06 agrega su registro | HU01, HU06 |
| `producto_proveedores` | `id`, `producto_id`, `proveedor_id` (null: precio sin proveedor conocido), `precio_compra` (> 0), `actualizado_en`. Único por producto + proveedor (`nulls not distinct`: máximo un precio sin proveedor). Un producto tiene al menos uno. **Un mismo producto que llega de varios proveedores es un solo producto con varias filas aquí**, nunca un producto repetido. **HU06 debe usar esta tabla** para "los productos que ofrece" el proveedor (no crear otra) | Inventario, HU06, HU05, HU07 |
| `ajustes_inventario` | `id`, `producto_id`, `existencia_anterior`, `existencia_nueva` (≥ 0 y distinta de la anterior), `motivo` (`conteo`, `danado`, `correccion`, `otro`), `nota` (obligatoria si es `otro`), `usuario_id`, `creado_en`. Cambios manuales de existencia; la llegada de compras (HU07) no pasa por aquí | Inventario |
| `pedidos` | `id` (el número del pedido, #1, #2...), `cliente_id`, `modalidad_pago` (`contado` \| `credito`), `estado`, `estado_pago`, `total`, `cuota_inicial`, `requiere_compra`, `modalidad_entrega` (`domicilio` \| `bodega`), `direccion_entrega`, `fecha_entrega_acordada`, `costo_envio`, `mensajero_id`, `creado_en` | HU01–HU05, HU08, HU09 |
| `detalle_pedido` | `pedido_id`, `producto_id`, `cantidad` (> 0), `valor_unitario`, `existencia_al_registrar` (≥ 0), `faltantes` (0 a `cantidad`); las dos últimas son lo que verificó HU02 al guardar y quedan en `null` en pedidos anteriores | HU01, HU02, HU03 |
| `pagos` | `id`, `pedido_id`, `tipo` (`cuota_inicial` \| `contado`), `valor`, `fecha`, `medio`, `comprobante`, `registrado_por` | HU04, HU09 |
| `compras` | `id` (el número de la compra), `proveedor_id` (obligatorio), `pedido_id` (opcional, para HU05), `estado` (`por_recibir` \| `recibida` \| `recibida_con_novedades`), `registrada_por`, `creada_en`, `recibida_por`, `recibida_en` (null mientras está por recibir) | HU07, HU05 |
| `detalle_compra` | `id`, `compra_id`, `producto_id` (único por compra), `cantidad_comprada` (> 0), `precio_compra` (> 0), `cantidad_recibida` (0 a comprada), `cantidad_aprobada` (0 a recibida) y `observaciones`; las tres últimas en null hasta la llegada. Faltantes = comprada − recibida; rechazadas = recibida − aprobada (se calculan, no se guardan) | HU07 |
| `mensajeros` | `id`, `nombre`, `telefono` | HU08 |
| `deudas` | `id`, `pedido_id` (único), `cliente_id`, `valor_total` (total del pedido), `cuota_inicial` (0 si no hubo), `costo_envio` (envío cargado al cliente, RN03), `saldo` (nace en `valor_total + costo_envio − cuota_inicial`), `estado` (`abierta` \| `cerrada`), `creada_en`, `cerrada_en` | HU10, HU16 |
| `abonos` | `id`, `deuda_id`, `valor` (> 0), `medio` (`efectivo` \| `transferencia_bancolombia` \| `transferencia_nequi`), `comprobante` (obligatorio en transferencia), `registrado_por`, `registrado_en` | HU14 |
| `envios_estado_cuenta` | `id`, `cliente_id`, `fecha`, `saldo_enviado` (> 0), `whatsapp_message_id`, `estado_entrega` (`sent` \| `delivered` \| `read` \| `failed`), `tipo` (`quincenal` \| `individual`), `simulado` (modo de prueba), `error` (motivo de Meta), `enviado_por`, `actualizado_en` (último aviso del webhook) | HU12 |
| `notificaciones` | `id`, `cliente_id`, `pedido_id`, `plantilla`, `whatsapp_message_id`, `estado_entrega`, `creado_en` | ADR 0002 |

Vistas derivadas (no se guardan a mano, así se cumple RN07):

- `lista_deudores`: clientes con suma de `saldo` de deudas abiertas > 0, con teléfono, local y saldo (HU13, HU16).
- `movimientos_estado_cuenta`: no es una vista de la base. HU15 arma los movimientos (compras, cuota inicial y abonos, por fecha) en `backend/servicios/cartera.py` en cada consulta.

`medio` admite: `efectivo`, `transferencia_bancolombia`, `transferencia_nequi`. Si es transferencia, `comprobante` es obligatorio (RN04).

### Registro de pedidos (HU01)

- Endpoints: `GET /api/clientes?telefono=`, `POST /api/clientes`, `GET /api/productos?q=`, `POST /api/productos`, `GET /api/productos/{id}/imagen`, `GET /api/proveedores`, `GET /api/pedidos`, `POST /api/pedidos`. Todos con `current_user`.
- El total lo calcula el backend con `calcular_total` (`backend/reglas/pedido.py`) y el precio de venta queda congelado en `detalle_pedido.valor_unitario`. Un producto repetido en el pedido se suma en una sola línea.
- El estado inicial lo decide `estado_inicial` (`backend/reglas/pedido.py`, HU03): un pedido a crédito con total ≥ $100.000 queda en `cuota_inicial_por_fijar` si se guarda sin valor de cuota, o en `esperando_cuota_inicial` si la cuota se fija al registrarlo (HU04); los demás quedan en `registrado` (contado con `estado_pago = pendiente_de_pago`).
- La respuesta de `POST /api/pedidos` incluye `requiere_cuota_inicial` (RN01).
- La imagen del producto llega en base64 dentro del JSON (JPG, PNG o WebP de máximo 2 MB) para no agregar dependencias de formularios multipart. El backend la sube al bucket privado `productos` (necesita `SUPABASE_URL` y `SUPABASE_SERVICE_ROLE_KEY`); sin ellas, en local se guarda en `IMAGENES_DIR` y en Vercel responde `503`. El navegador la pide a `/api/productos/{id}/imagen`, que exige sesión.

### Registrar proveedor (HU06)

- Endpoints (`current_user`, los tres roles): `POST /api/proveedores` (201), `GET /api/proveedores/lista` (nombre, teléfono y cuántos productos ofrece), `GET /api/proveedores/{id}` (detalle con los productos y su precio) y `PUT /api/proveedores/{id}` (editar, decisión de boriss, 14 dic 2026). `GET /api/proveedores` (id y nombre para los selectores de Inventario) sigue igual en `routers/productos.py`.
- Cuerpo de registrar y editar: `{ "nombre", "telefono", "productos": [{ "producto_id", "precio_compra" }] }`. `productos` es opcional (lista vacía).
- **Teléfono** (`backend/reglas/proveedor.py`): se normaliza como el del cliente (quita espacios, puntos, guiones, paréntesis y +57) y debe ser celular de 10 dígitos que empieza por 3 o fijo de Medellín (604 + 7 dígitos). Es único: `409` con `campo: "telefono"`, el mensaje "Ya hay un proveedor registrado con ese teléfono: *Nombre*" y `existente_id` para abrirlo.
- **Productos que ofrece**: son filas de `producto_proveedores` (no hay tabla nueva ni migración). Solo productos que existen, sin repetir y con precio de compra > 0. Se guardan en la **misma transacción** que el proveedor y se recalcula el precio de referencia de cada producto (el más alto).
- **Editar**: actualiza el precio de los productos que siguen, agrega los nuevos y quita los demás. No deja quitar un producto si este proveedor es su único precio de compra (`422` en `productos`), porque un producto siempre tiene al menos uno.
- Errores `422`: `nombre` ("Escribe el nombre del proveedor."), `telefono` ("Escribe el teléfono del proveedor." o el formato), `productos` (repetido, inexistente o único precio) y `precio_compra` de cada producto. Si faltan nombre y teléfono, llegan los dos.

### Calcular total (HU03)

- `POST /api/pedidos/calculo` (`current_user`) recibe `{ "lineas": [{ "producto_id", "cantidad" }], "modalidad_pago": "contado" | "credito" | null }` y responde `{ "lineas": [{ "producto_id", "cantidad", "valor_unitario", "subtotal", "existencia", "disponible", "faltantes" }], "total", "requiere_cuota_inicial", "requiere_compra" }`. **No guarda nada.** Los campos de existencias son de HU02.
- Usa los mismos precios del catálogo y las mismas reglas que `POST /api/pedidos` (`_productos_del_pedido`, `calcular_total`, `requiere_cuota_inicial`, `verificar_inventario`), así que el total que se ve es el que se guarda.
- `requiere_cuota_inicial` es `null` mientras no se elija la modalidad de pago.
- Errores `422` igual que al guardar: `lineas` ("Agrega al menos un producto." o "Uno de los productos ya no existe…"), `cantidad` y `modalidad_pago`.
- La pantalla de nuevo pedido lo llama cada vez que cambian productos, cantidades o modalidad (espera 300 ms). Mientras responde muestra un "Total provisional" con los precios que ya tiene; si falla, lo dice y el backend vuelve a calcular al guardar.

### Verificar inventario (HU02)

- Regla en `backend/reglas/inventario.py`: un producto está *Disponible* si su existencia es mayor o igual a la cantidad pedida; si no, faltan `cantidad − existencia` unidades (todas si la existencia es 0). Un pedido **requiere compra** si al menos un producto no alcanza. `esta_agotado`: existencia 0.
- Al guardar (`POST /api/pedidos`), en la misma transacción que el pedido, se guarda en cada línea de `detalle_pedido` la `existencia_al_registrar` y los `faltantes`, y en `pedidos.requiere_compra` el resultado. Lo guardado no cambia aunque la existencia cambie después: así el pedido muestra lo que se verificó ese día y HU05 sabe cuánto comprar. Los productos repetidos se suman antes de verificar.
- **No se apartan ni se descuentan unidades** al guardar (decisión de Sergio, 2 dic 2026): dos pedidos pueden contar con las mismas unidades. La existencia baja al despachar (HU08) y sube con la llegada de productos (HU07). Ver tema abierto en [CONTEXTO.md](CONTEXTO.md).
- `PedidoSalida.lineas[]` trae `existencia_al_registrar`, `disponible` y `faltantes` (en `null` para pedidos anteriores a HU02 y en las líneas de cartera); `PedidoSalida` y `PedidoEnLista` traen `requiere_compra`. `GET /api/pedidos?requiere_compra=true|false` filtra.
- Consulta de un producto (E3, E4): `GET /api/productos?q=&agotados=&limite=` busca por nombre, marca o peso sin importar mayúsculas y devuelve `existencia` y `agotado`. `limite` va de 1 a 500 (20 por defecto, el buscador de Nuevo pedido; la sección Inventario pide 500). Sin coincidencias responde `200` con lista vacía y la pantalla muestra "Producto no encontrado".

### Inventario: editar productos, proveedores y ajustes (no es una HU)

Pedido de Sergio (2 dic 2026), migración `20261202144427_inventario_editar_productos.sql`. Escenarios en el PR; pruebas en `backend/tests/api/test_inventario_productos.py`.

- **Varios proveedores por producto.** Un producto (nombre + marca + peso) puede venir de varios proveedores a precios distintos: cada proveedor y su precio es una fila de `producto_proveedores`. Al registrar (`POST /api/productos`) se pide el primero (`precio_compra` y `proveedor_id` opcional, como en HU01); los demás se agregan al editar. `productos.proveedor_id` se eliminó: la migración pasó su dato a la tabla nueva.
- **Precio de referencia:** `productos.precio_compra` es el más alto de sus proveedores (`precio_compra_de_referencia` en `backend/reglas/producto.py`). Con él se avisa si se vende por debajo del costo.
- **Reglas de la lista** (`error_en_proveedores`): al menos un precio, sin proveedores repetidos y máximo un precio "sin proveedor". Errores `422` en el campo `proveedores`.
- Endpoints (con `current_user`):
  - `GET /api/productos/{id}`: un producto, también desactivado.
  - `PUT /api/productos/{id}`: `nombre`, `marca`, `peso`, `valor_venta`, `proveedores` (`[{proveedor_id, precio_compra}]`) e `imagen` opcional (sin ella se conserva la actual; con ella se sube con un nombre nuevo y la anterior se borra después del commit). La existencia no se edita aquí. `409` si queda igual a otro producto.
  - `POST /api/productos/{id}/ajustes` (`existencia`, `motivo`, `nota`) y `GET /api/productos/{id}/ajustes` (historial, el más reciente primero, con `motivo_texto` y `usuario_nombre`). El ajuste y la existencia nueva se guardan en una transacción, con el producto bloqueado (`with_for_update`). Reglas en `error_en_ajuste` (`backend/reglas/inventario.py`).
  - `POST /api/productos/{id}/desactivar` y `/activar`.
  - `GET /api/productos?activos=si|no|todos`: `si` por defecto (Nuevo pedido nunca ofrece un desactivado); la sección Inventario pide `todos`.
- **`409` de producto repetido** (registrar o editar) trae `existente_id`: la sección Inventario ofrece "Abrir producto" para agregarle el proveedor en vez de duplicarlo.
- **Pedidos:** un producto desactivado no entra a pedidos nuevos (`422` en `lineas`: "X está desactivado. Quítalo del pedido o reactívalo en Inventario."). Cambiar el precio de venta no cambia los pedidos guardados (cada línea guarda su `valor_unitario`).
- `ProductoSalida` cambió: `proveedor_id` y `proveedor_nombre` se reemplazaron por `proveedores` (`[{proveedor_id, proveedor_nombre, precio_compra}]`, del más alto al más bajo) y se agregó `activo`. `imagen_url` lleva `?v=` para que el navegador no muestre la imagen anterior desde su caché.
- **Para HU05 y HU07:** qué proveedor se usa en cada compra lo deciden esas HU, eligiendo entre las filas de `producto_proveedores` del producto. Si una compra llega a otro precio, se actualiza la fila de ese proveedor (y así el precio de referencia).

### Cuota inicial (HU04)

- **Al registrar** (`POST /api/pedidos`): campo opcional `cuota_inicial`. Solo se acepta si el pedido es a crédito desde $100.000 (si no, `422` en `cuota_inicial`: "Este pedido no requiere cuota inicial..."). Con valor, el pedido nace en `esperando_cuota_inicial`; sin valor, en `cuota_inicial_por_fijar`.
- **Después**: `PUT /api/pedidos/{id}/cuota-inicial` `{ cuota_inicial }` fija o corrige la cuota mientras el pedido esté en `cuota_inicial_por_fijar` o `esperando_cuota_inicial`, y lo deja en `esperando_cuota_inicial`. Ya pagada o en un pedido que no la requiere: `409`.
- Rango ($10.000–$100.000, RN01): `422` en `cuota_inicial` con *"La cuota inicial debe estar entre $10.000 y $100.000"*. Lo valida `cuota_inicial_valida` (`backend/reglas/pedido.py`).
- **Pago**: `POST /api/pedidos/{id}/pago-cuota-inicial` `{ valor, fecha (AAAA-MM-DD), medio, comprobante }` responde `201` `{ pedido, pago, saldo_deuda }`. Solo desde `esperando_cuota_inicial` (si no, `409`). En una transacción (`backend/servicios/cuota_inicial.py`): guarda la fila en `pagos` (`tipo = cuota_inicial`), llama a `al_cambiar_estado(..., "cuota_inicial_abonada")` (crea la deuda de HU10 y, con HU05, autoriza la compra) y hace commit.
- Validaciones del pago (`backend/reglas/pago.py`): el valor debe ser **igual** a la cuota (`422` en `valor`: "La cuota inicial se paga en un solo pago por su valor completo ($X)."); la fecha puede ser de hoy o anterior, nunca futura (`422` en `fecha`); medio `efectivo`, `transferencia_bancolombia` o `transferencia_nequi` (`422` en `medio`); la transferencia exige comprobante (`422` en `comprobante`, RN04). En efectivo el comprobante no se guarda.
- Fecha guardada: si el pago es de hoy, la hora en que se registra; si es de un día anterior, el mediodía de ese día en hora de Colombia (así el estado de cuenta lo ordena después de la compra).
- **Tabla `pagos`**: la migración `20261215033000_hu04_pagos.sql` usa `create table if not exists` porque producción ya la tiene (commits revertidos del 1 dic, convertida a ids enteros el 3 dic). Agrega el índice único parcial `pagos_pedido_cuota_inicial_unico` (un pago de cuota por pedido). HU09 usa la misma tabla con `tipo = contado`.
- Pantalla: en `/pedidos`, los pedidos en *Cuota inicial por fijar* muestran **Fijar cuota** y los de *Esperando cuota inicial* muestran su cuota y **Registrar pago**; ambos abren un `PanelLateral` (`src/components/pedidos/cuota-inicial.tsx`). Desde el pago se puede **Corregir cuota**. *Nuevo pedido* muestra el campo *Cuota inicial* cuando el backend dice que la requiere.

### Compras y llegada de productos (HU07)

Decisiones del Product Owner (Alejandro, 12 dic 2026), tomadas cuando HU05 aún no creaba las compras (ahora las crea: ver [Autorizar compra (HU05)](#autorizar-compra-hu05)):

- **Primero la compra, después la llegada.** La Dueña registra la compra al proveedor (`por_recibir`) con el proveedor y, por producto, la cantidad y el precio de compra. La existencia no cambia hasta la llegada. **HU05** debe crear sus compras en estas mismas tablas (con `pedido_id`), no en otras.
- **Revisión de calidad por unidades.** En la llegada se anota, por producto, cuántas unidades llegaron y cuántas pasan la revisión. Solo las aprobadas suben a `productos.existencia`. Si hay rechazadas, las observaciones son obligatorias.
- **La compra se cierra en su llegada**, aunque falten unidades: queda `recibida` si llegó todo y todo pasó la revisión, o `recibida_con_novedades` si faltó o se rechazó algo. Lo que llegue después se registra como otra compra. No pueden llegar más unidades de las compradas; un producto puede llegar en 0 (faltan todas), pero cada llegada necesita al menos una unidad.
- **Producto nuevo (E2):** se registra con los mismos datos de HU01 (`POST /api/productos`, con imagen) y existencia 0, desde el panel de la compra y con el proveedor de la compra. Al registrar la llegada queda con las unidades aprobadas. "Referencia" del escenario = marca + peso.
- **Precio:** al registrar la llegada, para cada producto que llegó (al menos una unidad), el precio de la compra queda como el precio de ese proveedor en `producto_proveedores` (se agrega la fila si no estaba) y se recalcula el precio de referencia (el más alto).

Reglas en `backend/reglas/compras.py` (con pruebas en `backend/tests/reglas/test_compras.py`): `unidades_faltantes`, `unidades_rechazadas`, `unidades_que_suben`, `error_en_linea_de_llegada`, `llegada_vacia`, `estado_tras_llegada`, `total_compra` y `primer_repetido`.

Endpoints (`current_user`; los tres roles pueden usarlos):

- `GET /api/compras?estado=por_recibir|recibida|recibida_con_novedades`: las más recientes primero, hasta 200.
- `POST /api/compras` `{ proveedor_id, lineas: [{ producto_id, cantidad_comprada, precio_compra }] }` → `201`. `422` por campo con la ruta de la línea (`lineas.2.cantidad_comprada`): cantidad o precio en 0, negativos o no numéricos (E5), producto repetido, desactivado o inexistente, proveedor inexistente.
- `GET /api/compras/{id}`: `404` "La compra no existe.".
- `POST /api/compras/{id}/llegada` `{ lineas: [{ producto_id, cantidad_recibida, cantidad_aprobada, observaciones }] }`, una línea por cada producto de la compra. En **una transacción** con la compra y los productos bloqueados (`FOR UPDATE`): guarda lo recibido, suma las aprobadas a la existencia, actualiza el precio del proveedor y cierra la compra. `409` "Esta compra ya se recibió…" si ya tenía llegada.
- `CompraSalida`: `proveedor`, `estado`, `total`, `unidades_compradas`, `unidades_aprobadas`, `unidades_rechazadas` y `unidades_faltantes` (null mientras está por recibir), quién y cuándo la registró y la recibió, y `lineas` con `subtotal`, `cantidad_rechazada` y `cantidad_faltante` calculados por el backend.
- `ErrorCampo` (servicios) acepta `ruta` (p. ej. `("lineas", 2)`), para que un `422` que se descubre con la base de datos llegue al campo exacto de la línea, igual que los de Pydantic.
- Inicio: `GET /api/inicio` trae `compras_por_recibir` (regla `compra_por_recibir` en `backend/reglas/inicio.py`).
- La demostración del sprint 1 no borra un producto de demostración que esté en una compra.

### Autorizar compra (HU05)

Decisiones de Magdiel (14 dic 2026):

- **Cuándo** (RN01): un pedido que requiere compra (HU02) y **no** pide cuota inicial (contado, o crédito menor a $100.000) pasa a `autorizado` en la misma transacción en que se guarda (E1). Un crédito desde $100.000 que requiere compra pasa a `autorizado` cuando entra a `cuota_inicial_abonada`, después de crear su deuda (E2). Mientras espera la cuota no se autoriza y el pedido lo dice (E3). Un pedido sin faltantes no pasa por `autorizado`.
- **Qué se compra**: por cada producto, las unidades que faltaban al guardar el pedido (`detalle_pedido.faltantes`), al **proveedor más barato** de `producto_proveedores` (empate: el de menor id). Se crea **una compra `por_recibir` por proveedor**, con `pedido_id`, en las tablas de HU07; su llegada se registra igual que cualquier compra.
- **Producto sin proveedor** (solo tiene el precio "sin proveedor"): el pedido igual queda `autorizado`, pero sin compra para ese producto, y avisa "Compra autorizada, pero X no tiene proveedor: regístrala a mano en Compras.".
- **Pedidos anteriores a HU05**: los que quedaron en `registrado` con faltantes no se autorizan solos; siguen contando en "necesitan compra" y su compra se registra a mano (HU07).

Reglas en `backend/reglas/autorizacion.py` (pruebas en `backend/tests/reglas/test_autorizacion.py`): `puede_autorizar`, `aviso_autorizacion`, `proveedor_mas_barato`, `agrupar_por_proveedor` y `aviso_sin_proveedor`.

Servicio `backend/servicios/autorizacion.py`:

- `autorizar_si_corresponde(session, pedido, usuario_id)`: no hace commit. La llaman `crear_pedido` (E1) y `al_cambiar_estado` (E2), que ya es el punto único que usará HU04.
- `avisos_sin_proveedor(session, pedidos)`: en una consulta, el aviso de cada pedido autorizado con productos sin proveedor.

API (sin endpoints nuevos):

- `PedidoSalida` y `PedidoEnLista` traen `aviso_compra`: el aviso de E3 o el de "sin proveedor", o null. `PedidoEnLista.compra_sin_proveedor` sirve para filtrar.
- Inicio: `requieren_compra` cuenta solo pedidos con faltantes **aún no autorizados** (`ESTADOS_ANTES_DE_AUTORIZAR` en `backend/reglas/inicio.py`). Los autorizados pasan a contarse en `compras_por_recibir`. `autorizados_sin_proveedor` es nuevo.

### Cartera: generación de la deuda (HU10)

- La deuda **no se crea desde un endpoint**. La genera `al_cambiar_estado(session, pedido, estado_nuevo)` de `backend/servicios/cartera.py`, que cambia el estado del pedido y, si corresponde según `backend/reglas/cartera.py`, crea la deuda. No hace commit: **HU04** (al registrar la cuota completa, `cuota_inicial_abonada`) y **HU08** (al registrar la entrega, `entregado`) deben llamarla dentro de su transacción en vez de asignar `pedido.estado` a mano.
- **HU08**: cuando fije `pedidos.costo_envio` de un pedido a crédito desde $100.000 (su deuda ya existe), debe llamar a `cargar_envio_a_deuda(session, pedido)` para sumar el envío que le toca al cliente.
- Endpoints (con `current_user`): `GET /api/deudas?estado=abierta|cerrada` (tabla de Cartera) y `GET /api/clientes/{id}/deudas` (deudas del cliente, la más antigua primero, con productos, saldo de cada una y `saldo_total` de las abiertas; lo usa **HU11**). Cliente inexistente: `404` "El cliente no existe.".
- Pantalla: `/cartera`, pestaña *Deudas abiertas* (`/cartera?vista=deudas`).

### Estado de cuenta (HU11)

- Endpoints (con `current_user`, los tres roles):
  - `GET /api/clientes/{id}/estado-de-cuenta`: `{ cliente, fecha_consulta, situacion, saldo_total, compras }`. Cada compra es una deuda (abierta o cerrada) con `pedido_id` (el número del pedido), `fecha_compra` (fecha del pedido), `productos`, `valor_total`, `costo_envio`, `valor_compra` (= total + envío), `cuota_inicial`, `abonos`, `saldo` y `estado`. Ordenadas por fecha de compra, la más antigua primero. `fecha_consulta` va en hora de Colombia (UTC−5).
  - `GET /api/clientes/{id}/estado-de-cuenta.pdf`: el mismo contenido en PDF (`Content-Disposition: attachment`, `estado-de-cuenta-<teléfono>-<fecha>.pdf`). `409` "El cliente no tiene movimientos: no hay estado de cuenta para exportar." si no tiene deudas.
  - `GET /api/clientes/buscar?q=`: hasta 20 clientes (`id`, `nombre`, `telefono`) cuyo nombre contiene `q` o cuyo teléfono empieza por esos dígitos; incluye clientes sin deudas. `422` en `q` si tiene menos de 2 caracteres.
  - Cliente inexistente: `404` "El cliente no existe.".
- `situacion` la decide `situacion_estado_cuenta` (`backend/reglas/cartera.py`): `sin_movimientos` (nunca tuvo deudas, E4), `al_dia` (tuvo deudas y el saldo total es $0, E3) o `con_saldo` (E1). La interfaz no la recalcula.
- **Abonos**: cada compra trae sus abonos (HU14), del más antiguo al más reciente, con fecha, medio, comprobante y valor; la pantalla y el PDF los muestran. HU15 no necesita otro endpoint: el estado de cuenta se arma en cada consulta (RN07).
- **PDF**: `backend/servicios/estado_cuenta_pdf.py` con **fpdf2** (Python puro, sin binarios). Fuente base Helvetica: cubre el español; un carácter fuera de ella (un emoji) se cambia por "?" en vez de romper la descarga. HU12 puede reutilizar `generar_pdf(estado)` para el envío por WhatsApp.
- Pantallas: buscador *Estado de cuenta* en `/cartera`, el nombre del cliente en la tabla de deudas abre su estado de cuenta, y la página `/cartera/clientes/[id]` muestra el saldo, cada compra (tabla en escritorio, tarjetas en celular) y el botón *Exportar PDF* (deshabilitado si no hay movimientos).
- La página exporta `instant = false`: es la primera ruta dinámica del panel y el menú del layout (`MenuPanel`) lee la URL con `usePathname()` fuera de `<Suspense>`. La próxima ruta dinámica (p. ej. un detalle de pedido) tendrá el mismo aviso; la solución de fondo es envolver el menú en `<Suspense>` en el layout.
- **Movimientos (HU15, RN07):** la respuesta trae además `movimientos`: cada compra (`tipo = compra`, `cargo` = `valor_compra`), su cuota inicial (`cuota_inicial`, en `abono`) y cada abono (`abono`, con `medio`), ordenados por fecha, el más antiguo primero, con el `saldo` del cliente después de cada uno. El último `saldo` es igual a `saldo_total`. Lo calcula `movimientos_con_saldo` (`backend/reglas/cartera.py`); con la misma fecha va primero la compra, luego su cuota y luego los abonos. La cuota se fecha cuando nació la deuda (es cuando se registró su pago, HU04) y nunca antes de la compra. Nada se guarda: una deuda (HU10) o un abono (HU14) nuevos aparecen en la siguiente consulta, en pantalla y en el PDF (tabla *Movimientos* antes del *Detalle de compras*).
- **Todos los pedidos (decisión de Sergio, 17 dic 2026):** el estado de cuenta es el registro de todos los pedidos del cliente, no solo los de crédito. Un pedido de contado **pagado** entra a `movimientos` como `compra_contado` (cargo) y `pago_contado` (abono, con su `medio`) por el mismo valor, con `deuda_id = null`: el saldo sube y vuelve a bajar. Los pedidos que aún no mueven el saldo (contado sin pagar, crédito antes de su deuda) van en `pedidos_en_curso` (valor = total + envío a cargo del cliente) y no suman a `saldo_total`. `pedidos_contado` cuenta los de contado. Con cualquiera de ellos la situación ya no es `sin_movimientos` sino `al_dia` (si no debe nada), así que se puede exportar el PDF y enviar el estado de cuenta por WhatsApp. Esto cambia lo que pedían HU11 E1 ("no incluye pedidos de contado") y E4 para un crédito sin deuda.

### Lista de deudores (HU13)

- **No hay tabla ni migración**: la lista se arma en cada consulta con las deudas abiertas (vista derivada, RN07). Por eso el cliente entra solo cuando nace su deuda (E1, la genere HU04 o HU08), aparece una sola vez aunque tenga varias deudas y su saldo es la suma (E2), y sale solo cuando el saldo llega a $0 (HU16 no tiene que "sacarlo"). Ningún servicio escribe en una lista.
- Regla: `es_deudor(saldo_total)` en `backend/reglas/cartera.py` (saldo > $0). Servicio: `lista_deudores(session)` en `backend/servicios/cartera.py`; cuenta solo deudas abiertas con saldo > 0.
- Endpoint (con `current_user`, los tres roles): `GET /api/deudores` → `[{ cliente: {id, nombre, telefono}, direccion_trabajo, numero_local, saldo, deudas }]`, el de mayor saldo primero y, a igual saldo, por nombre. HU12 puede usarlo para saber a quién enviar el estado de cuenta de la quincena (RN06), filtrando por `acepta_whatsapp`.
- El Inicio usa la misma función: `clientes_con_saldo` y `mayor_saldo` de `GET /api/inicio` salen de `lista_deudores`, así el número del Inicio y el de la lista no se separan.
- Pantalla: `/cartera` abre en la pestaña *Deudores* (tabla en escritorio, tarjetas en celular): nombre (abre el estado de cuenta), teléfono, local (dirección de trabajo · Local N, o solo la dirección si no tiene número), número de deudas y saldo pendiente. Estados: cargando, vacío ("Nadie debe nada por ahora") y error con *Reintentar*.
- Pendiente: el contador de deudores al lado de *Cartera* en el menú (`docs/diseno.md`) no entró en HU13 para no chocar con los cambios del menú de HU06 y HU07; puede agregarse después leyendo `clientes_con_saldo`.

### Registrar abono (HU14)

- **A qué se abona** (decisión de Magdiel, 14 dic 2026; cierra el tema abierto 3 de CONTEXTO.md): cada abono va contra **una deuda**. La pantalla sugiere la más antigua con saldo, y el abono no puede superar el saldo de esa deuda.
- **Quién**: Dueña, Contador y Administrador (tema abierto 5).
- Endpoint: `POST /api/deudas/{id}/abonos` con `{ valor, medio, comprobante }` → `201 { abono, deuda_id, pedido_id, saldo_anterior, saldo, saldada, deuda_cerrada, pedido_cerrado, saldo_cliente }` (los tres últimos los agrega HU16).
  - `422` con campo: `valor` *"El abono debe ser mayor a $0."* o *"El abono no puede ser mayor que el saldo pendiente ($ X)."*; `medio` *"El medio de pago debe ser efectivo o transferencia (Bancolombia o Nequi)."*; `comprobante` *"Escribe el número de comprobante de la transferencia."* En efectivo el comprobante no se guarda.
  - `409` *"La deuda ya está cerrada: no recibe abonos."*; `404` *"La deuda no existe."*.
- Reglas en `backend/reglas/cartera.py`: `validar_abono` (RN05), `saldo_tras_abono`, `medio_valido` y `requiere_comprobante` (RN04), `deuda_saldada`.
- Servicio `backend/servicios/abonos.py`, en una transacción con la deuda bloqueada (`FOR UPDATE OF deudas`): guarda el abono y baja `deudas.saldo`. Si el saldo queda en $0 llama a **`al_saldar_deuda(session, deuda)`**, que cierra la deuda (**HU16**, ver abajo).
- Pantalla: en el estado de cuenta (`/cartera/clientes/[id]`), botón principal *Registrar abono* y uno por cada compra abierta con saldo. Abre un `PanelLateral` con la deuda (la más antigua por defecto), el valor (con *Abonar todo el saldo*), el medio en control segmentado y el comprobante si es transferencia. Desde la tabla de Cartera se llega por el nombre del cliente (no se agregó botón ahí para no chocar con HU13).
- Inicio del Contador y del Administrador: indicador *Abonos de esta quincena* (suma y cantidad desde el 1 o el 16, hora de Colombia) y la lista *Sin abonar hace más de 30 días*, que cuenta desde el último abono o, sin abonos, desde que nació la deuda.

### Cerrar deuda (HU16)

- **RN08**: cuando un abono deja el saldo de la deuda en $0, `al_saldar_deuda` (`backend/servicios/abonos.py`), en la misma transacción del abono, pone `deudas.estado = 'cerrada'` y `cerrada_en`, y si el pedido ya está *Entregado* lo pasa a *Cerrado*. Reglas puras en `backend/reglas/cartera.py`: `cerrar_deuda_ahora`, `cerrar_pedido_al_saldar` y `cerrar_pedido_al_entregar`.
- **Pagada antes de la entrega** (decisión de Alejandro, 15 dic 2026): un crédito desde $100.000 tiene deuda desde que paga la cuota inicial, así que puede quedar en $0 antes de despacharse. La deuda se cierra igual, pero el pedido sigue su camino; cuando HU08 registra la entrega, `al_cambiar_estado` ve la deuda cerrada y lo deja en *Cerrado* en vez de *Entregado*.
- **Lista de deudores**: no se toca. Se arma con las deudas abiertas con saldo (HU13), así que el cliente sale solo si ya no debe nada, sigue con el saldo de las demás si le quedan y vuelve solo si le nace otra deuda.
- Una deuda cerrada no se reabre ni se borra: sigue en el estado de cuenta con su fecha de cierre (`cerrada_en` en cada compra de `GET /api/clientes/{id}/estado-de-cuenta`) y un abono a ella responde `409` *"La deuda ya está cerrada: no recibe abonos."*.
- Migración `*_hu16_cerrar_deudas_saldadas.sql`: sin tablas nuevas; cierra las deudas que quedaron abiertas en $0 antes de HU16 (con la fecha de su último abono) y pasa a *Cerrado* sus pedidos entregados.
- Pantalla: el toast del abono dice qué hizo el sistema (*"Saldo en $0. Se cerró la deuda y el pedido #12 pasó a Cerrado. El cliente salió de la lista de deudores."*, con variantes si le quedan otras deudas o si el pedido aún no se entrega). Cada compra cerrada del estado de cuenta muestra *Cerrada el …*.
- Inicio del Contador y del Administrador: indicador *Deudas cerradas esta quincena* (`deudas_cerradas_quincena` de `GET /api/inicio`, desde el 1 o el 16).
- Fuera de HU16: un crédito desde $100.000 cuya cuota inicial es igual al total no genera deuda (HU10), así que su pedido no pasa a *Cerrado* por esta vía.

### Pago de contado (HU09)

- Un pedido de contado nace con `estado_pago = pendiente_de_pago` (E1) y nada lo marca como pagado solo.
- `POST /api/pedidos/{id}/pago-contado` (los tres roles) con `valor`, `fecha` (hoy o antes), `medio` (RN04) y `comprobante` si es transferencia (E3). Mismos campos y mensajes que el pago de la cuota inicial (HU04).
- **El pago es único y por el valor exacto** (decisión de Sergio, 15 dic 2026): total del pedido + envío a cargo del cliente (RN03) si ya se conoce el costo del envío. `valor_pago_contado` en `GET /api/pedidos` dice cuánto es. Menos o más → 422 en `valor`; pedido ya pagado o a crédito → 409.
- Guarda una fila en `pagos` (`tipo = contado`) y deja el pedido `pagado` en la misma transacción. HU08 ya exige ese pago antes de despachar.
- Pantalla: botón *Registrar pago* en Pedidos (tabla y tarjetas) para los de contado pendientes; panel lateral `src/components/pedidos/pago-contado.tsx`.

### Enviar estado de cuenta por WhatsApp (HU12)

- Todo lo que habla con Meta está en `backend/whatsapp/` (ADR 0002): `cliente.py` (sube el PDF como media y envía la plantilla), `plantillas.py` (texto de cada plantilla, una sola fuente para enviar, mostrar y crear en Meta) y `webhook.py`.
- **Proveedor** (16 dic 2026): `get_whatsapp_client` devuelve la Cloud API (`cliente.py`) o UltraMsg (`ultramsg.py`) según lo elegido en Configuración o `WHATSAPP_PROVIDER`; los dos cumplen `ProveedorWhatsApp`. Con UltraMsg el texto de la plantilla sale como pie del PDF, sin plantillas aprobadas (ADR 0002).
- **Modo de prueba**: sin token o sin ID del número (ni en Configuración ni en el entorno), con el interruptor de Configuración o con `WHATSAPP_TEST_MODE=true`, no se llama a Meta: el envío se guarda con `simulado = true` y al cliente no le llega nada. Así funciona hoy, mientras Meta no está lista (decisión de Sergio, 15 dic 2026).
- `POST /api/envios/quincena` (E1, E4): un envío por cliente con saldo > 0 que acepta WhatsApp. Los que no aceptan WhatsApp se saltan y se informan (`omitidos`); los que ya lo recibieron desde el día de cobro también, así que repetir el envío solo reintenta los fallidos. Un fallo de Meta queda como `failed` con su motivo y no detiene a los demás.
- `POST /api/clientes/{id}/envio-estado-de-cuenta` (E2): solo a ese cliente, **también si está al día** (decisión de Sergio, 16 dic 2026: envío manual, p. ej. como paz y salvo). 409 si nunca tuvo movimientos o no acepta WhatsApp. La quincena sigue saltando a los que están al día (E4).
- E3: `GET /api/clientes/{id}/estado-de-cuenta` trae `ultimo_envio` y `GET /api/clientes/lista` trae `ultimo_envio_estado_cuenta`. Los fallidos no cuentan como envío.
- `GET /api/envios`: día de cobro (RN06: el 15 y el último día del mes), si falta el envío de la quincena, cuántos faltan, quién no acepta WhatsApp e historial (100 últimos).
- Webhook `GET/POST /api/whatsapp/webhook`: el POST solo se procesa con firma `X-Hub-Signature-256` válida; sin `WHATSAPP_APP_SECRET` se rechaza todo. Un estado nunca retrocede (leído no vuelve a entregado).
- Configuración (solo Administrador, `require_role()`): `GET /api/whatsapp/estado` (sin secretos, solo si están configurados y de dónde salen), `PUT /api/whatsapp/configuracion` (guarda la conexión; secretos en blanco = conservar), `DELETE /api/whatsapp/configuracion/{campo}` (quita un secreto), `POST /api/whatsapp/probar` y `GET /api/whatsapp/plantillas`.
- Tabla `config_whatsapp` (una fila, `id = 1`): IDs, versión, `modo_prueba` y el token y los secretos cifrados con Fernet (`WHATSAPP_ENCRYPTION_KEY` o llave derivada de `SESSION_SECRET`). Lo guardado en la app gana sobre las variables de entorno (`backend/whatsapp/credenciales.py`).
- Plantillas (categoría utilidad, idioma `es`, PDF en el encabezado): `estado_cuenta_quincenal` y `estado_cuenta_actualizado`. Se crean en Meta con `uv run python -m backend.scripts.create_whatsapp_templates --pdf <ejemplo.pdf>` (necesita `WHATSAPP_APP_ID`).

### Verificar despacho y registrar la entrega (HU08)

- **Alcance** (decisión de Magdiel, 14 dic 2026): HU08 cubre el despacho **y** la entrega. *Entregado* es donde nace la deuda del crédito menor a $100.000 (HU10), y ninguna otra HU lo registraba. El repartidor se escribe en el pedido (nombre y teléfono), sin catálogo de mensajeros.
- Columnas nuevas en `pedidos` (migración `*_hu08_despacho.sql`): `repartidor_nombre`, `repartidor_telefono` (celular válido o null), `despachado_en`, `despachado_por`, `entregado_en`. La modalidad, la dirección, la fecha acordada y el costo de envío ya existían (HU01).
- Reglas en `backend/reglas/despacho.py`, con pruebas:
  - **Pago (E3)**: contado con `estado_pago = pagado` (HU09); crédito desde $100.000 fuera de *Cuota inicial por fijar* y *Esperando cuota inicial* (HU04). *Autorizado* (HU05) cuenta como cuota abonada.
  - **Existencias (E4)**: se miden con la existencia **de hoy**, no la del registro (HU02).
  - **Condiciones (E5)**: modalidad y fecha y hora siempre; a domicilio también dirección y costo de envío.
  - **Envío (RN03)**: en bodega es $0; a domicilio lo escribe la Dueña y lo paga el cliente solo si compró menos de 2 unidades.
  - Se despacha desde *Registrado*, *Cuota Inicial Abonada* o *Autorizado*; se entrega desde *Despachado* o *Listo para recoger*.
- Endpoints:
  - `GET /api/pedidos/{id}`: detalle del pedido con entrega y repartidor (los tres roles). Lo pueden reusar HU04 y HU09.
  - `GET /api/pedidos/{id}/despacho`: la revisión `{ accion, puede_despachar, pago_pendiente, faltantes, condiciones_faltantes, costo_envio, envio_cliente, unidades }` (los tres roles).
  - `PUT /api/pedidos/{id}/entrega` (Dueña): guarda las condiciones y el repartidor. `422` por campo; `409` si el pedido ya salió.
  - `POST /api/pedidos/{id}/despachar` (Dueña): vuelve a revisar todo con el pedido y los productos bloqueados (`FOR UPDATE`), **descuenta las unidades del inventario** (tema abierto 8), deja *Despachado* (domicilio) o *Listo para recoger* (bodega) y, si la deuda ya existía (crédito desde $100.000), le suma el envío con `cargar_envio_a_deuda`. `409` con `campo` `pago`, `existencias`, `entrega` o `estado` y el motivo.
  - `POST /api/pedidos/{id}/entregar` (Dueña): pasa a *Entregado* con `al_cambiar_estado`; en crédito menor a $100.000 nace la deuda (HU10). `409` si no se ha despachado.
- La lista de pedidos trae `listo_para_despachar` (pago, existencias de hoy y condiciones completas) y tiene el filtro *Listos para despachar*.
- Pantalla: cada pedido de la lista abre su detalle en un `PanelLateral` con la revisión (✓ / ✗ con el motivo), el formulario de entrega (solo Dueña y Administrador) y los botones *Despachar* / *Marcar listo para recoger* y luego *Marcar entregado* / *Marcar recogido*. El Contador lo ve en solo lectura.
- Fuera de HU08: el cierre del pedido de contado entregado y pagado (*Cerrado*). Lo dice la tabla de estados, pero ninguna HU lo pide de forma explícita.

### Sección Clientes (no es una HU)

Pedido de Sergio (2 dic 2026): una sección para ver a todos los clientes, corregir sus datos y llegar a sus pedidos. Se trabajó con el flujo de una HU (preguntas, plan aprobado, pruebas por escenario), pero **no está en el Product Backlog** de Notion. Pruebas en `backend/tests/api/test_clientes_seccion.py` (`test_clientes_e1_...` a `e9`).

- Endpoints (con `current_user`):
  - `GET /api/clientes/lista`: todos los clientes en orden alfabético con sus datos y `saldo_pendiente` (suma de sus deudas abiertas con `saldo_cliente`, RN07).
  - `GET /api/clientes/{id}`: datos del cliente. `404` "El cliente no existe.".
  - `PUT /api/clientes/{id}`: corrige los datos con las mismas validaciones del registro (HU01). El teléfono se puede cambiar; si es de otro cliente, `409` "Ya hay un cliente registrado con ese teléfono." (campo `telefono`). Los pedidos y deudas siguen unidos al cliente por su `id`.
  - `GET /api/pedidos?cliente_id=`: el listado de pedidos de siempre, filtrado por cliente.
- No se eliminan clientes (tienen pedidos y deudas). No hubo migración.
- Pantalla `/clientes`: tabla en escritorio y tarjetas en celular, filtro *Con saldo*, buscador por nombre o teléfono (en el navegador, sobre la lista completa) y *Nuevo cliente*. Cada cliente abre un panel lateral con sus datos, su saldo, todos sus pedidos, *Editar datos*, *Ver estado de cuenta* y *Nuevo pedido*, que abre el panel de Nuevo pedido con el cliente ya elegido (`NuevoPedido` recibe `clienteInicial`). Al guardar el pedido se vuelve al panel del cliente.
- Si se desmarca *Acepta WhatsApp*, el cliente deja de recibir mensajes (HU12 debe respetar `acepta_whatsapp`).

### Inicio por rol (no es una HU)

- `GET /api/inicio` (`current_user`) devuelve, para los tres roles por igual, los indicadores (`cartera_por_cobrar`, `clientes_con_saldo`, `pedidos_en_curso`, `productos_agotados`), los pendientes de la Dueña (`cuota_inicial_por_fijar`, `esperando_cuota_inicial`, `contado_sin_pagar`, `requieren_compra`, `agotados`) y los del Contador (`mayor_saldo`, `deudas_antiguas`, `deudas_antiguas_lista`). Solo lee.
- Qué cuenta como pendiente vive en `backend/reglas/inicio.py`: un pedido está en curso hasta *Entregado* o *Cerrado*; una deuda es antigua si sigue abierta hace más de 30 días (`DIAS_DEUDA_ANTIGUA`; con HU14 se medirá desde el último abono). Las listas cortas traen hasta 5 filas (`LIMITE_LISTA_INICIO`).
- El frontend (`src/components/inicio/inicio-por-rol.tsx`) solo decide el orden según `role`. Los pendientes enlazan a `/pedidos?filtro=cuota_inicial_por_fijar|esperando_cuota_inicial|pendiente_de_pago|requiere_compra` e `/inventario?filtro=agotados`, que abren la lista con ese filtro.
- Cada HU nueva agrega aquí sus campos (ver CLAUDE.md, "Panel de cada rol").

### Demostración del sprint 1 (no es una HU)

HU10 y HU11 dependen de estados que llegan después: *Cuota Inicial Abonada* (HU04) y *Entregado* (HU08) en el sprint 2, y el cierre de la deuda (HU14, HU16) en el sprint 3. Para mostrarlas en el despliegue (decisión del equipo para la entrega del sprint 1, 1 dic 2026):

- `backend/servicios/demo.py` crea, en una sola transacción, 3 clientes de muestra (teléfonos `3990000001`–`3990000003`, `acepta_whatsapp = false`), 3 productos con una imagen de muestra guardada en `demo/` y 5 pedidos. Los nombres no llevan etiqueta «Demo» (decisión de Sergio, 1 dic 2026, para que la demostración se vea como datos reales): los clientes se reconocen por teléfono y nombre, y los productos por la ruta de imagen `demo/`. El total y el estado inicial salen de las reglas de HU01 y HU03, y los cambios de estado pasan por `al_cambiar_estado` (HU10): **las deudas las genera el código real**.
- Lo único simulado: asignar la cuota inicial y el envío (lo harán HU04 y HU08) y cerrar en $0 la deuda de un cliente (lo harán HU14 y HU16).
- Escenarios: Laura con saldo (crédito < $100.000 entregado con envío, crédito ≥ $100.000 con cuota pagada y un pedido de contado que no genera deuda), Camila al día (deuda cerrada) y Valentina sin movimientos (pedido a crédito registrado, sin entregar).
- Endpoints, solo Administrador (`require_role()`): `GET /api/demo/sprint1` (si está cargada), `POST /api/demo/sprint1` (`409` si ya está cargada o si un cliente real usa uno de esos teléfonos) y `DELETE /api/demo/sprint1` (borra los clientes de muestra con todos sus pedidos y deudas, también los registrados en vivo, y los productos con imagen en `demo/` que ningún pedido real use).
- Pantalla: tarjeta *Datos de demostración del sprint 1* en Inicio, visible solo para el Administrador.
- **Uso**: el día de la entrega, entrar como Administrador → *Cargar* → hacer la demostración → *Borrar*. Cuando HU04, HU08, HU14 y HU16 estén en `main`, se borran `backend/servicios/demo.py`, `backend/routers/demo.py`, `backend/schemas/demo.py`, sus pruebas y `src/components/demo-sprint1.tsx`.

## Estados del pedido

`pedidos.estado` (flujo del pedido):

| Valor | Significado | Se llega cuando |
| --- | --- | --- |
| `registrado` | Pedido guardado | Se crea un pedido que no requiere cuota inicial (HU01) |
| `cuota_inicial_por_fijar` | Falta fijar el valor de la cuota | Se crea un pedido a crédito con total ≥ $100.000 sin valor de cuota (HU03) |
| `esperando_cuota_inicial` | Cuota fijada, falta su pago | La Dueña fija la cuota al registrar el pedido o después ($10.000–$100.000, HU04) |
| `cuota_inicial_abonada` | Cuota pagada completa | Se registra el pago de la cuota; se crea la deuda (HU04, HU10) |
| `autorizado` | Compra al proveedor autorizada | Requiere compra y (no requiere cuota, o ya está abonada) (HU05) |
| `listo_para_recoger` | Listo en bodega | Pasa la verificación de despacho con modalidad bodega; se descuenta el inventario (HU08) |
| `despachado` | Salió con el mensajero | Pasa la verificación de despacho con modalidad domicilio; se descuenta el inventario (HU08) |
| `entregado` | El cliente lo recibió | La Dueña registra la entrega o la recogida (HU08); si es crédito < $100.000, se crea la deuda (HU10) |
| `cerrado` | Terminado | Contado entregado y pagado, o su deuda llegó a $0 (HU16) |

`pedidos.estado_pago` (solo pedidos de contado): `pendiente_de_pago` → `pagado` (HU09). En pedidos a crédito es `null`.

En la interfaz se muestran con su nombre legible: "Registrado", "Esperando cuota inicial", "Cuota Inicial Abonada", "Autorizado", "Listo para recoger", "Despachado", "Entregado", "Cerrado", "Pendiente de pago", "Pagado".

### Estados de la compra

`compras.estado` (HU07):

| Valor | Significado | Se llega cuando |
| --- | --- | --- |
| `por_recibir` | Compra registrada, aún no llega a la bodega | La Dueña registra la compra (HU07), o HU05 la crea al autorizar el pedido |
| `recibida` | Llegó completa y todo pasó la revisión de calidad | Se registra la llegada sin faltantes ni rechazadas |
| `recibida_con_novedades` | Llegó con faltantes o con unidades rechazadas | Se registra la llegada y faltó o se rechazó algo. La compra queda cerrada |

En la interfaz: "Por recibir", "Recibida completa" y "Recibida con novedades" (`BadgeCompra` de `src/components/estado-pedido.tsx`).

## Autenticación y permisos

Decisión: [ADR 0003](decisiones/0003-login-propio.md). Lo técnico de esta parte va en inglés.

1. La persona entra en `/login` con su **número de documento y su clave**. El documento acepta puntos y espacios ("1.020.304.050") y se guarda solo con números.
2. `POST /api/auth/login` (`{ "document", "password" }`) verifica la clave (hash Argon2id) y pone la cookie `maga_session` con un JWT HS256 firmado con `SESSION_SECRET`, válido 12 horas (`HttpOnly`, `Secure`, `SameSite=Lax`). Respuestas: `200` con el usuario, `401` "El documento o la clave no son correctos." (igual si el documento no existe), `422` por campo, `429` tras 5 intentos fallidos (bloqueo de 15 minutos).
3. El navegador manda la cookie solo en cada llamada a `/api/*`; `src/lib/api.ts` no maneja tokens. `POST /api/auth/logout` la borra y `GET /api/me` devuelve `document`, `name`, `role` y `must_change_password`.
4. `backend/auth.py` verifica el token y carga el usuario. Dependencias: `current_user` (endpoints del negocio) y `require_role("admin")` (configuración). Si la clave cambió o el usuario está inactivo, responde `401`. El rol `admin` pasa todos los `require_role`.
5. `src/proxy.ts` solo redirige según exista la cookie (sin ella, todo va a `/login?next=<ruta>`; con ella, `/login` va al inicio). Quien decide si la sesión es válida es la API: si `/api/me` responde `401`, el panel cierra la sesión.
6. No hay registro público. La migración `20261130011500_initial_users.sql` crea las tres cuentas iniciales con la **clave temporal `MagaMakeUp2026`**:

   | Cuenta | Documento | Rol |
   | --- | --- | --- |
   | Dueña | `1111111111` | `duena` |
   | Contador | `2222222222` | `contador` |
   | Administrador | `3333333333` | `admin` |

   Mientras `must_change_password` es verdadero, la API solo permite `/api/me`, cambiar la clave y cerrar sesión; el resto responde `403` "Cambia tu clave temporal para continuar." y el panel lleva a `/change-password`.
7. `POST /api/auth/password` (`{ "current_password", "new_password" }`) cambia la clave (mínimo 8 caracteres y distinta de la actual), quita la marca de clave temporal y entrega una cookie nueva. Errores `422` en `current_password` ("La clave actual no es correcta.") o `new_password`.
8. Para crear otra cuenta o restablecer una clave: `uv run python -m backend.scripts.create_user --document <n> --name "<nombre>" --role admin|duena|contador` (pide la clave por consola; mínimo 8 caracteres). Cambiar la clave cierra sus sesiones y quita el bloqueo.

**Permisos (decisión de Sergio, 2026-11-29):** los tres roles tienen acceso a los mismos módulos del negocio. Lo que cambia es el **enfoque del panel** de cada uno según sus funciones: qué ve primero en el inicio y qué accesos rápidos tiene. Por eso los endpoints del negocio usan `current_user`, no `require_role`. Cómo se ve cada panel: [diseno.md](diseno.md#paneles-por-rol).

| Rol | Enfoque del panel | Exclusivo del rol |
| --- | --- | --- |
| Dueña (`duena`) | Pedidos, clientes, cuota inicial, pagos de contado, despacho, proveedores, compras y llegada de productos | — |
| Contador (`contador`) | Cartera, deudores, abonos y envío de estados de cuenta | — |
| Administrador (`admin`) | Vista general del estado del sistema | Configuración de la Cloud API de WhatsApp, plantillas y estado del sistema: `require_role("admin")` |

`require_role("admin")` es, por ahora, el único uso previsto de `require_role`. El admin pasa cualquier `require_role`.

## Entornos y variables

| Variable | Dónde | Para qué |
| --- | --- | --- |
| `SESSION_SECRET` | Back | Firma los tokens de sesión. Al menos 32 caracteres aleatorios (`python -c "import secrets; print(secrets.token_urlsafe(48))"`). Distinto en local, Preview y Production; rotarlo cierra todas las sesiones |
| `DATABASE_URL` | Back | Conexión a Postgres. En Vercel, la del *pooler* en **modo sesión** (`*.pooler.supabase.com:5432`, la "non pooling" de la integración de Vercel). No uses `db.<ref>.supabase.co`: solo tiene IPv6 y falla desde Vercel. Acepta `postgres://` tal cual; el backend abre una conexión por petición (`NullPool`) |
| `SUPABASE_URL` | Back | URL del proyecto, para Supabase Storage (imágenes de productos, HU01) |
| `SUPABASE_SERVICE_ROLE_KEY` | Back | Supabase Storage: imágenes de productos (HU01) y, si se usa, PDF |
| `IMAGENES_DIR` | Back | Solo local: carpeta para las imágenes cuando no hay Supabase Storage (por defecto `.local/imagenes`) |
| `WHATSAPP_*` | Back | Cloud API de Meta, ver [ADR 0002](decisiones/0002-whatsapp-cloud-api.md) |

Entornos: **local** (solo Postgres 17 en Docker con `compose.yaml`; no se instala Supabase ni su CLI), **preview** (un deploy de Vercel por PR) y **producción** (rama `main`). Preview y producción usan el proyecto de Supabase en la nube; la configuración de Vercel y Supabase la administra Sergio.

## Decisiones pendientes

- **PDF del estado de cuenta** (HU11): se genera en el backend con `fpdf2` (librería pura de Python) para poder reutilizarlo en el envío por WhatsApp (HU12).
- **WhatsApp**: decidido, Cloud API de Meta con plantillas *utility* para estados de cuenta y notificaciones de pedido ([ADR 0002](decisiones/0002-whatsapp-cloud-api.md)). Código en `backend/whatsapp/`.
