# Graph Report - Maga_Makeup_Management_Software  (2026-12-15)

## Corpus Check
- 206 files · ~103,944 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 8 file(s) not represented in the graph (top: (none) 5, .mdc 1, .example 1)

## Summary
- 2242 nodes · 5994 edges · 108 communities (89 shown, 19 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 152 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `84d9a544`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- buscar_cliente
- schemas/clientes.py
- schemas/pedidos.py
- main.py
- cn
- api.ts
- test_hu04_cuota_inicial.py
- inicio-por-rol.tsx
- Guía de diseño de la interfaz
- steps
- test_hu01_pedidos.py
- get_session
- estado_cuenta_pdf.py
- imagenes.py
- test_hu03_calcular_total.py
- db
- compilerOptions
- test_hu10_deudas.py
- current_user
- test_cartera.py
- components.json
- modelos/__init__.py
- Contexto del proyecto Maga Make Up
- package.json
- lista-pedidos.tsx
- cuota_inicial.py
- dependencies
- engines
- texto_obligatorio
- Cómo trabajamos
- Reglas de negocio
- db-reset.mjs
- eslint.config.mjs
- CLAUDE.md
- scripts
- estado-cuenta.tsx
- test_hu14_abonos.py
- 0002 · WhatsApp con la Cloud API de Meta
- Cuándo usar cada una
- pull_request_template.md
- cn
- historia-usuario.md
- NNNN · Título corto de la decisión
- app/layout.tsx
- logged_in_user
- 0001 · Stack: Next.js + FastAPI + Supabase en un solo proyecto de Vercel
- 0003 · Inicio de sesión propio con número de documento y clave
- Maga Make Up · Gestión de pedidos y estados de cuenta
- Instrucciones para GitHub Copilot
- vercel.json
- pnpm-workspace.yaml
- estado_de_cuenta_pdf
- .claude/CLAUDE.md
- panel-cliente.tsx
- maga-makeup-api
- test_clientes_seccion.py
- cargar_demo
- Reglas para Windsurf
- nuevo-pedido.tsx
- test_inventario.py
- api/conftest.py
- GEMINI.md · Reglas para Gemini
- test_inicio.py
- ErrorAlmacen
- test_pedido.py
- hash_password
- test_hu02_verificar_inventario.py
- test_hu01_clientes.py
- react
- lista-inventario.tsx
- reglas/proveedor.py
- test_inventario_productos.py
- error
- test_initial_users.py
- servicios/pedidos.py
- Backlog por sprint
- reglas/pago.py
- proxy.ts
- routers/cartera.py
- DetallePedido
- 0004 · Ids enteros que suben de uno en uno
- servicios/demo.py
- cuota_inicial.py
- routers/proveedores.py
- envio_cargado_al_cliente
- test_hu06_proveedores.py
- test_demo_sprint1.py
- servicios/proveedores.py
- servicios/clientes.py
- al_cambiar_estado
- servicios/inicio.py
- schemas/cartera.py
- test_hu15_estado_cuenta_actualizado.py
- reglas/inicio.py
- registrar_abono
- _movimientos
- AbonoNuevo
- .check_telefono
- genera_deuda

## God Nodes (most connected - your core abstractions)
1. `cn()` - 71 edges
2. `get_session()` - 54 edges
3. `error()` - 38 edges
4. `react` - 37 edges
5. `formatearPesos()` - 36 edges
6. `User` - 35 edges
7. `lucide-react` - 34 edges
8. `Producto` - 31 edges
9. `Cliente` - 30 edges
10. `current_user()` - 29 edges

## Surprising Connections (you probably didn't know these)
- `Sprint 1 · 27 nov – 2 dic 2026` --references--> `al_cambiar_estado()`  [INFERRED]
  docs/backlog.md → backend/servicios/cartera.py
- `Decisión` --references--> `Id`  [INFERRED]
  docs/decisiones/0004-ids-enteros.md → src/lib/api.ts
- `Despliegue en Vercel` --references--> `main()`  [INFERRED]
  docs/arquitectura.md → backend/scripts/create_user.py
- `Estados de la compra` --references--> `BadgeCompra()`  [INFERRED]
  docs/arquitectura.md → src/components/estado-pedido.tsx
- `Badges de inventario` --references--> `BadgeInventario()`  [INFERRED]
  docs/diseno.md → src/components/estado-pedido.tsx

## Import Cycles
- None detected.

## Communities (108 total, 19 thin omitted)

### Community 0 - "buscar_cliente"
Cohesion: 0.14
Nodes (8): actualizar_cliente(), buscar_cliente(), buscar_clientes(), listar_clientes(), registrar_cliente(), ver_cliente(), ClienteEnLista, ClienteSalida

### Community 1 - "schemas/clientes.py"
Cohesion: 0.10
Nodes (21): logged_in_user(), session_user(), to_current_user(), User, _field_error(), login(), logout(), me() (+13 more)

### Community 2 - "schemas/pedidos.py"
Cohesion: 0.12
Nodes (3): registrar_manejadores(), Health, health()

### Community 3 - "main.py"
Cohesion: 0.20
Nodes (28): _campos(), _compra(), _existencia(), _llegada(), _proveedor_id(), test_hu07_compra_con_proveedor_o_producto_que_no_existe(), test_hu07_compra_no_repite_productos(), test_hu07_compra_que_no_existe() (+20 more)

### Community 4 - "cn"
Cohesion: 0.08
Nodes (49): RegistrarAbono(), Errores, texto(), MENSAJES, CampoCantidad(), Errores, Linea, MENSAJES (+41 more)

### Community 5 - "api.ts"
Cohesion: 0.05
Nodes (40): TEXTOS, TONOS, COMPRAS, ESTADOS, INVENTARIO, Inventario, Tono, TONOS (+32 more)

### Community 6 - "test_hu04_cuota_inicial.py"
Cohesion: 0.10
Nodes (14): borrar_demo(), borrar_demo(), ResultadoBorrado, AlmacenImagenes, ajustar_existencia(), buscar_productos(), crear_producto(), _duplicado() (+6 more)

### Community 7 - "inicio-por-rol.tsx"
Cohesion: 0.12
Nodes (26): HomePage(), ApiStatus(), Accion, Carga, DemoSprint1(), cargar(), QUE_MUESTRA, Atencion() (+18 more)

### Community 8 - "Guía de diseño de la interfaz"
Cohesion: 0.07
Nodes (30): 10. Accesibilidad, 11. Movimiento, 12. Marca, 13. Lista de revisión antes de pedir review, 1. Principios, 2. Colores, 3. Tipografía, 4. Espaciado, radios y sombras (+22 more)

### Community 9 - "steps"
Cohesion: 0.10
Nodes (23): runs-on, steps, concurrency, cancel-in-progress, group, runs-on, steps, jobs (+15 more)

### Community 10 - "test_hu01_pedidos.py"
Cohesion: 0.27
Nodes (18): _campos(), _cuantos(), _pedido(), test_hu01_contado_desde_100000_si_se_guarda(), test_hu01_e1_consecutivos_crecen_de_uno_en_uno(), test_hu01_e1_credito_menor_a_100000_queda_registrado(), test_hu01_e1_domicilio_sin_direccion_usa_la_de_trabajo(), test_hu01_e1_pedido_de_contado_queda_registrado_con_consecutivo() (+10 more)

### Community 11 - "get_session"
Cohesion: 0.10
Nodes (20): get_session(), activar_producto(), ajustar_existencia(), buscar_productos(), desactivar_producto(), editar_producto(), historial_de_ajustes(), imagen_producto() (+12 more)

### Community 12 - "estado_cuenta_pdf.py"
Cohesion: 0.07
Nodes (53): EstadoCuenta, MovimientoEstadoCuenta, _alto_texto(), _compra(), concepto_movimiento(), _dato(), _Documento, _en_colombia() (+45 more)

### Community 13 - "imagenes.py"
Cohesion: 0.11
Nodes (26): require_role(), _login(), test_setup_login_document_with_letters_returns_422_with_message(), test_setup_login_empty_password_returns_422_with_message(), test_setup_login_five_failed_attempts_lock_for_15_minutes(), test_setup_login_inactive_user_cannot_log_in(), test_setup_login_logout_clears_the_cookie(), test_setup_login_me_returns_the_logged_in_user() (+18 more)

### Community 14 - "test_hu03_calcular_total.py"
Cohesion: 0.12
Nodes (26): _campos(), test_hu01_cliente_exige_nombre_y_direcciones(), test_hu01_clientes_exige_sesion(), test_hu01_e3_busca_cliente_existente_por_telefono_con_espacios(), test_hu01_e3_registra_cliente_nuevo_y_queda_disponible(), test_hu01_e3_telefono_inexistente_avisa_que_el_cliente_no_existe(), test_hu01_e4_cliente_sin_campo_telefono_no_se_guarda(), test_hu01_e4_cliente_sin_telefono_no_se_guarda() (+18 more)

### Community 15 - "db"
Cohesion: 0.12
Nodes (16): environment, healthcheck, image, ports, volumes, POSTGRES_DB, POSTGRES_PASSWORD, POSTGRES_USER (+8 more)

### Community 16 - "compilerOptions"
Cohesion: 0.11
Nodes (18): compilerOptions, allowJs, esModuleInterop, incremental, isolatedModules, jsx, lib, module (+10 more)

### Community 17 - "test_hu10_deudas.py"
Cohesion: 0.15
Nodes (15): AbonoSalida, CompraEstadoCuenta, DeudaEnLista, DeudaSalida, DeudasCliente, LineaSalida, a_lista(), a_salida() (+7 more)

### Community 18 - "current_user"
Cohesion: 0.16
Nodes (18): current_user(), Arquitectura, Autenticación y permisos, Calcular total (HU03), Cartera: generación de la deuda (HU10), Decisiones pendientes, Despliegue en Vercel, Enrutamiento (+10 more)

### Community 19 - "test_cartera.py"
Cohesion: 0.10
Nodes (24): abono_mayor_que_saldo(), deuda_saldada(), medio_valido(), _pesos(), requiere_comprobante(), saldo_cliente(), saldo_inicial(), saldo_tras_abono() (+16 more)

### Community 20 - "components.json"
Cohesion: 0.11
Nodes (17): aliases, components, hooks, lib, ui, utils, iconLibrary, rsc (+9 more)

### Community 21 - "modelos/__init__.py"
Cohesion: 0.12
Nodes (14): Base, Abono, Compra, DetalleCompra, DetallePedido, AjusteInventario, Producto, ProductoProveedor (+6 more)

### Community 22 - "Contexto del proyecto Maga Make Up"
Cohesion: 0.12
Nodes (17): 10. El equipo, 11. Fuentes y vigencia, 1. El negocio, 2. El problema, 3. La solución (modelo verbal de la solución), 4. Actores y roles, 5. Ciclo de vida de un pedido, 6. Reglas de negocio (+9 more)

### Community 23 - "package.json"
Cohesion: 0.14
Nodes (19): devDependencies, concurrently@10.0.7, tailwindcss@4.3.3, @tailwindcss/turbopack@4.3.3, @types/node@^20, @types/react@^19, @types/react-dom@^19, typescript@^5 (+11 more)

### Community 24 - "lista-pedidos.tsx"
Cohesion: 0.06
Nodes (55): ClientesPage(), metadata, metadata, PedidosPage(), Contenido(), registrado(), ExportarPdf(), Chip() (+47 more)

### Community 25 - "cuota_inicial.py"
Cohesion: 0.25
Nodes (19): _cambiar(), _cuantas(), _pedido(), test_hu10_cliente_inexistente_responde_404(), test_hu10_deudas_exigen_sesion(), test_hu10_e1_credito_menor_100000_genera_deuda_al_entregar(), test_hu10_e1_credito_menor_100000_no_genera_deuda_antes_de_entregar(), test_hu10_e2_credito_desde_100000_genera_deuda_al_pagar_cuota() (+11 more)

### Community 26 - "dependencies"
Cohesion: 0.14
Nodes (14): dependencies, class-variance-authority@0.7.1, clsx@2.1.1, lucide-react@^1.73.0, next@16.4.6, react@19.3.0, react-dom@19.3.0, tailwind-merge@3.7.1 (+6 more)

### Community 29 - "texto_obligatorio"
Cohesion: 0.35
Nodes (3): ClienteNuevo, validar_telefono(), texto_obligatorio()

### Community 30 - "Cómo trabajamos"
Cohesion: 0.13
Nodes (15): 1. Tomar una historia de usuario, 2. Ramas, 3. Commits, 4. Pull requests, 5. Base de datos, 6. Pruebas, 7. Trabajar con Claude, 8. Decisiones técnicas (+7 more)

### Community 31 - "Reglas de negocio"
Cohesion: 0.17
Nodes (12): Constantes, Generación de la deuda (HU10), Otras reglas de los criterios de aceptación, Reglas de negocio, RN01 · Autorización por monto, RN02 · Costo de envío en devoluciones, RN03 · Costo de envío regular, RN04 · Medios de pago (+4 more)

### Community 32 - "db-reset.mjs"
Cohesion: 0.11
Nodes (15): postgres@3.4.9, postgres, file, stamp, databaseUrl, LOCAL_HOSTS, migrate, ROOT (+7 more)

### Community 33 - "eslint.config.mjs"
Cohesion: 0.33
Nodes (5): eslintConfig, eslint@^9, eslint-config-next@16.4.6, eslint, eslint-config-next

### Community 34 - "CLAUDE.md"
Cohesion: 0.17
Nodes (11): Al terminar, Antes de escribir código, Convenciones, Dónde va cada cosa, El proyecto, graphify, Límites, Seguridad: `main` es producción (obligatorio) (+3 more)

### Community 35 - "scripts"
Cohesion: 0.15
Nodes (13): scripts, build, db:down, db:migrate, db:new, db:reset, db:up, dev (+5 more)

### Community 36 - "estado-cuenta.tsx"
Cohesion: 0.12
Nodes (23): EstadoCuentaPage(), instant, metadata, Aviso(), Carga, Compra(), concepto(), EsqueletoEstadoCuenta() (+15 more)

### Community 37 - "test_hu14_abonos.py"
Cohesion: 0.18
Nodes (26): _abonar(), deuda(), _deuda(), _mensaje(), test_hu14_abono_no_toca_otras_deudas(), test_hu14_borrar_la_demo_tambien_borra_sus_abonos(), test_hu14_deuda_cerrada_no_recibe_abonos(), test_hu14_deuda_inexistente() (+18 more)

### Community 38 - "0002 · WhatsApp con la Cloud API de Meta"
Cohesion: 0.25
Nodes (8): 0002 · WhatsApp con la Cloud API de Meta, Alternativas consideradas, Consecuencias, Contexto, Cómo funciona, Decisión, Plantillas propuestas (borrador, a aprobar en Meta), Variables de entorno (solo backend)

### Community 39 - "Cuándo usar cada una"
Cohesion: 0.25
Nodes (8): Construir la interfaz, Cuándo usar cada una, Documentar, entregar y operar, Herramientas del repositorio que no son skills, Planear y diseñar, Revisar y depurar, Skills de Claude para este proyecto, WhatsApp (Cloud API de Meta)

### Community 40 - "pull_request_template.md"
Cohesion: 0.25
Nodes (7): Base de datos, Capturas o video, Checklist, Escenarios de aceptación, Historia de usuario, Notas para quien revisa, Qué cambia

### Community 41 - "cn"
Cohesion: 0.07
Nodes (30): nextConfig, next, ChangePasswordPage(), metadata, LoginPage(), metadata, PanelLayout(), ChangePasswordForm() (+22 more)

### Community 42 - "historia-usuario.md"
Cohesion: 0.29
Nodes (6): Depende de, E1 · Título, Escenarios de aceptación, Historia, Notas técnicas, Reglas de negocio relacionadas

### Community 43 - "NNNN · Título corto de la decisión"
Cohesion: 0.33
Nodes (5): Alternativas consideradas, Consecuencias, Contexto, Decisión, NNNN · Título corto de la decisión

### Community 44 - "app/layout.tsx"
Cohesion: 0.29
Nodes (4): lora, metadata, poppins, viewport

### Community 45 - "logged_in_user"
Cohesion: 0.08
Nodes (12): get_settings(), Settings, create_token(), password_fingerprint(), read_token(), _secret(), client(), db() (+4 more)

### Community 46 - "0001 · Stack: Next.js + FastAPI + Supabase en un solo proyecto de Vercel"
Cohesion: 0.40
Nodes (5): 0001 · Stack: Next.js + FastAPI + Supabase en un solo proyecto de Vercel, Alternativas consideradas, Consecuencias, Contexto, Decisión

### Community 47 - "0003 · Inicio de sesión propio con número de documento y clave"
Cohesion: 0.40
Nodes (5): 0003 · Inicio de sesión propio con número de documento y clave, Alternativas consideradas, Consecuencias, Contexto, Decisión

### Community 48 - "Maga Make Up · Gestión de pedidos y estados de cuenta"
Cohesion: 0.40
Nodes (5): Documentación, Maga Make Up · Gestión de pedidos y estados de cuenta, Puesta en marcha local, Roles del sistema, Stack

### Community 49 - "Instrucciones para GitHub Copilot"
Cohesion: 0.22
Nodes (8): 1. La rama `main` es producción, 2. Antes de escribir código, 3. Base de datos, 4. Secretos, datos y WhatsApp, 5. Antes de abrir el PR, 6. Convenciones del código, 7. Límites, Instrucciones para GitHub Copilot

### Community 50 - "vercel.json"
Cohesion: 0.50
Nodes (3): framework, rewrites, $schema

### Community 52 - "estado_de_cuenta_pdf"
Cohesion: 0.22
Nodes (9): 1. La rama `main` es producción, 2. Antes de escribir código, 3. Base de datos, 4. Secretos, datos y WhatsApp, 5. Antes de abrir el PR, 6. Convenciones del código, 7. Límites, AGENTS.md · Reglas para agentes de IA (+1 more)

### Community 55 - "panel-cliente.tsx"
Cohesion: 0.15
Nodes (14): CarteraPage(), metadata, BuscarCliente(), Busqueda, Carga, ListaDeudas(), EstadoPedido(), ClienteResumen (+6 more)

### Community 64 - "test_clientes_seccion.py"
Cohesion: 0.26
Nodes (16): _campos(), _deuda(), _otro_cliente(), _pedido(), test_clientes_e1_lista_todos_en_orden_alfabetico_con_saldo_de_deudas_abiertas(), test_clientes_e2_sin_clientes_la_lista_viene_vacia(), test_clientes_e3_ver_un_cliente_devuelve_sus_datos(), test_clientes_e4_conservar_el_mismo_telefono_no_es_conflicto() (+8 more)

### Community 65 - "cargar_demo"
Cohesion: 0.14
Nodes (5): cargar_demo(), estado_demo(), DemoBorrada, DemoCargada, EstadoDemo

### Community 66 - "Reglas para Windsurf"
Cohesion: 0.22
Nodes (8): 1. La rama `main` es producción, 2. Antes de escribir código, 3. Base de datos, 4. Secretos, datos y WhatsApp, 5. Antes de abrir el PR, 6. Convenciones del código, 7. Límites, Reglas para Windsurf

### Community 67 - "nuevo-pedido.tsx"
Cohesion: 0.05
Nodes (41): error_en_linea_de_llegada(), estado_tras_llegada(), LineaLlegada, llegada_vacia(), primer_repetido(), total_compra(), unidades_faltantes(), unidades_que_suben() (+33 more)

### Community 68 - "test_inventario.py"
Cohesion: 0.12
Nodes (23): DisponibilidadLinea, error_en_ajuste(), esta_agotado(), esta_disponible(), ItemInventario, unidades_faltantes(), verificar_inventario(), verificar_linea() (+15 more)

### Community 70 - "GEMINI.md · Reglas para Gemini"
Cohesion: 0.25
Nodes (8): 1. La rama `main` es producción, 2. Antes de escribir código, 3. Base de datos, 4. Secretos, datos y WhatsApp, 5. Antes de abrir el PR, 6. Convenciones del código, 7. Límites, GEMINI.md · Reglas para Gemini

### Community 71 - "test_inicio.py"
Cohesion: 0.12
Nodes (16): compra_por_recibir(), contado_sin_pagar(), cuota_inicial_por_fijar(), esperando_cuota_inicial(), necesita_compra(), pedido_en_curso(), test_hu14_quincena_va_del_1_al_15_y_del_16_a_fin_de_mes_en_hora_de_colombia(), test_inicio_duena_ve_compras_por_recibir() (+8 more)

### Community 72 - "ErrorAlmacen"
Cohesion: 0.21
Nodes (3): ErrorAlmacen, AlmacenLocal, AlmacenSupabase

### Community 73 - "test_pedido.py"
Cohesion: 0.13
Nodes (19): agrupar_lineas(), calcular_total(), cuota_inicial_valida(), estado_inicial(), estado_pago_inicial(), LineaPedido, requiere_cuota_inicial(), tipo_real_de_imagen() (+11 more)

### Community 74 - "hash_password"
Cohesion: 0.10
Nodes (12): get_engine(), normalize_url(), ChangePasswordRequest, LoginRequest, main(), is_valid_document(), normalize_document(), hash_password() (+4 more)

### Community 75 - "test_hu02_verificar_inventario.py"
Cohesion: 0.21
Nodes (17): _linea(), _pedido(), test_hu02_consultar_inventario_requiere_sesion(), test_hu02_e1_e2_calculo_previo_muestra_existencias_sin_guardar(), test_hu02_e1_existencias_suficientes_marca_disponible_y_no_requiere_compra(), test_hu02_e1_lista_de_pedidos_muestra_que_no_requiere_compra(), test_hu02_e2_existencia_menor_muestra_existencia_y_faltantes_y_requiere_compra(), test_hu02_e2_filtro_de_pedidos_que_requieren_compra() (+9 more)

### Community 76 - "test_hu01_clientes.py"
Cohesion: 0.10
Nodes (29): ComprasPage(), metadata, Abierta, Carga, Filtro, FILTROS, ListaCompras(), llegada() (+21 more)

### Community 77 - "react"
Cohesion: 0.11
Nodes (26): lucide-react, react, metadata, ProveedoresPage(), State, claseBoton, Carga, describir() (+18 more)

### Community 78 - "lista-inventario.tsx"
Cohesion: 0.11
Nodes (17): InventarioPage(), metadata, HistorialAjustes(), Carga, estadoDe(), Filtro, ListaInventario(), accion() (+9 more)

### Community 79 - "reglas/proveedor.py"
Cohesion: 0.12
Nodes (12): normalizar_telefono(), telefono_valido(), error_en_productos_ofrecidos(), normalizar_telefono_proveedor(), productos_que_quedarian_sin_precio(), telefono_proveedor_valido(), test_setup_users_migration_creates_three_accounts_with_temporary_password(), test_hu01_e4_telefono_se_normaliza_y_valida() (+4 more)

### Community 80 - "test_inventario_productos.py"
Cohesion: 0.09
Nodes (35): AlmacenEnMemoria, _campos(), test_hu01_busca_productos_por_nombre_o_marca(), test_hu01_e5_imagen_que_no_es_jpg_png_ni_webp_se_rechaza(), test_hu01_e5_precios_deben_ser_mayores_a_cero(), test_hu01_e5_producto_exige_precio_de_compra_y_de_venta(), test_hu01_e5_producto_sin_imagen_no_se_guarda(), test_hu01_e5_proveedor_es_opcional_pero_debe_existir() (+27 more)

### Community 81 - "error"
Cohesion: 0.15
Nodes (8): AjusteNuevo, _DatosProducto, _leer_imagen(), _precio_compra(), PrecioProveedor, ProductoEditado, ProductoNuevo, error()

### Community 83 - "servicios/pedidos.py"
Cohesion: 0.11
Nodes (15): calcular_pedido(), listar_pedidos(), registrar_pedido(), CalculoPedido, LineaCalculada, LineaNueva, PedidoEnLista, PedidoParaCalcular (+7 more)

### Community 84 - "Backlog por sprint"
Cohesion: 0.40
Nodes (5): Backlog por sprint, Fuera del backlog actual, Sprint 1 · 27 nov – 2 dic 2026, Sprint 2 · 3 – 9 dic 2026, Sprint 3 · 10 – 15 dic 2026

### Community 85 - "reglas/pago.py"
Cohesion: 0.18
Nodes (9): error_en_proveedores(), precio_compra_de_referencia(), vende_por_debajo_del_costo(), test_hu01_e5_aviso_cuando_se_vende_por_debajo_del_costo(), test_inventario_e3_al_menos_un_precio(), test_inventario_e3_aviso_de_venta_bajo_costo_usa_el_precio_mas_alto(), test_inventario_e3_precio_de_referencia_es_el_mas_alto_de_los_proveedores(), test_inventario_e3_proveedores_validos() (+1 more)

### Community 87 - "routers/cartera.py"
Cohesion: 0.16
Nodes (5): deudas_de_cliente(), estado_de_cuenta(), estado_de_cuenta_pdf(), listar_deudas(), registrar_abono()

### Community 88 - "DetallePedido"
Cohesion: 0.21
Nodes (11): Cliente, Deuda, Pedido, _deuda(), _pedido(), test_inicio_cartera_del_contador(), test_inicio_cuenta_pendientes_de_la_duena(), test_inicio_mismos_datos_para_duena_y_contador() (+3 more)

### Community 89 - "0004 · Ids enteros que suben de uno en uno"
Cohesion: 0.40
Nodes (5): 0004 · Ids enteros que suben de uno en uno, Alternativas consideradas, Consecuencias, Contexto, Decisión

### Community 90 - "servicios/demo.py"
Cohesion: 0.13
Nodes (9): cargar_demo(), ClienteCargado, _ClienteDemo, _crear_pedido(), demo_cargada(), _imagen_png(), _PedidoDemo, _ProductoDemo (+1 more)

### Community 91 - "cuota_inicial.py"
Cohesion: 0.21
Nodes (5): _cantidad_no_negativa(), _id(), LineaCompraNueva, LineaLlegadaNueva, _lista()

### Community 92 - "routers/proveedores.py"
Cohesion: 0.15
Nodes (9): editar_proveedor(), listar_proveedores(), registrar_proveedor(), ver_proveedor(), ProductoOfrecidoSalida, ProveedorDetalle, ProveedorEnLista, detalle() (+1 more)

### Community 93 - "envio_cargado_al_cliente"
Cohesion: 0.24
Nodes (5): envio_a_cargo_del_cliente(), envio_cargado_al_cliente(), test_hu10_envio_con_2_o_mas_unidades_lo_asume_la_duena(), test_hu10_envio_con_menos_de_2_unidades_lo_paga_el_cliente(), test_hu10_sin_costo_de_envio_no_se_carga_nada()

### Community 94 - "test_hu06_proveedores.py"
Cohesion: 0.26
Nodes (18): _campos(), _cuantos(), test_hu06_contador_tambien_puede_registrar(), test_hu06_detalle_y_404(), test_hu06_e1_fijo_de_medellin_es_valido(), test_hu06_e1_guarda_productos_que_ofrece(), test_hu06_e1_registro_exitoso_aparece_en_listado(), test_hu06_e2_telefono_duplicado_no_se_guarda() (+10 more)

### Community 95 - "test_demo_sprint1.py"
Cohesion: 0.21
Nodes (15): admin(), _contar(), _estado_de_cuenta(), test_demo_borra_tambien_la_version_con_etiqueta(), test_demo_borrar_quita_solo_lo_de_demostracion(), test_demo_borrar_sin_datos_no_hace_nada(), test_demo_carga_clientes_pedidos_y_deudas(), test_demo_deja_cada_escenario_de_hu10_y_hu11() (+7 more)

### Community 96 - "servicios/proveedores.py"
Cohesion: 0.25
Nodes (11): ProveedorNuevo, _actualizar_referencia(), _conflicto(), crear_proveedor(), editar_proveedor(), _guardar(), obtener(), _por_telefono() (+3 more)

### Community 97 - "servicios/clientes.py"
Cohesion: 0.14
Nodes (8): actualizar_cliente(), buscar(), buscar_por_telefono(), crear_cliente(), listar_con_saldo(), obtener(), Conflicto, NoEncontrado

### Community 98 - "al_cambiar_estado"
Cohesion: 0.25
Nodes (7): al_cambiar_estado(), cargar_envio_a_deuda(), _cliente_y_deudas(), _deuda_del_pedido(), generar_deuda(), listar_deudas(), _unidades()

### Community 99 - "servicios/inicio.py"
Cohesion: 0.22
Nodes (8): _resumen(), ClienteConSaldo, DeudaAntigua, Inicio, ProductoAgotado, ClienteResumen, _cliente(), resumen()

### Community 101 - "test_hu15_estado_cuenta_actualizado.py"
Cohesion: 0.29
Nodes (9): _abono(), _deuda(), _movimientos(), test_hu15_e1_abono_aparece_con_el_nuevo_saldo(), test_hu15_e2_compra_con_cuota_inicial_muestra_la_cuota_como_movimiento(), test_hu15_e2_nueva_deuda_se_incluye_y_suma_al_saldo_total(), test_hu15_e3_cliente_sin_deudas_no_tiene_movimientos(), test_hu15_e3_compras_y_abonos_se_ordenan_por_fecha() (+1 more)

### Community 102 - "reglas/inicio.py"
Cohesion: 0.22
Nodes (8): deuda_antigua(), dias_desde(), inicio_de_quincena(), ultimo_movimiento(), _utc(), test_hu14_sin_abonar_se_mide_desde_el_ultimo_abono(), test_inicio_contador_ve_deudas_de_mas_de_30_dias(), test_inicio_dias_desde_acepta_fechas_sin_zona_y_no_da_negativos()

### Community 103 - "registrar_abono"
Cohesion: 0.20
Nodes (5): AbonoRegistrado, a_salida(), abonos_por_deuda(), al_saldar_deuda(), registrar_abono()

### Community 104 - "_movimientos"
Cohesion: 0.27
Nodes (6): es_cargo(), Movimiento, movimientos_con_saldo(), _movimientos(), test_hu15_e1_abono_y_cuota_restan_y_la_compra_suma(), test_hu15_e3_movimientos_por_fecha_con_saldo_acumulado()

### Community 107 - "genera_deuda"
Cohesion: 0.36
Nodes (5): genera_deuda(), momento_de_deuda(), test_hu10_e1_credito_menor_100000_genera_deuda_al_entregar(), test_hu10_e2_credito_desde_100000_genera_deuda_al_pagar_cuota(), test_hu10_e4_pedido_de_contado_nunca_genera_deuda()

## Knowledge Gaps
- **3 isolated node(s):** `ADR-0003`, `ADR-0003`, `maga-makeup-api`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 818 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **19 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Estados del pedido` connect `test_inicio.py` to `current_user`?**
  _High betweenness centrality (0.274) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `error()` (e.g. with `login()` and `update_password()`) actually correct?**
  _`error()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0003`, `ADR-0003`, `maga-makeup-api` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `buscar_cliente` be split into smaller, more focused modules?**
  _Cohesion score 0.13846153846153847 - nodes in this community are weakly interconnected._
- **Why does `BadgeCompra()` connect `test_hu01_clientes.py` to `Guía de diseño de la interfaz`, `cn`, `api.ts`, `test_inicio.py`?**
  _High betweenness centrality (0.271) - this node is a cross-community bridge._
- **Should `schemas/clientes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09663120567375887 - nodes in this community are weakly interconnected._
- **Why does `Estados de la compra` connect `test_inicio.py` to `test_hu01_clientes.py`?**
  _High betweenness centrality (0.271) - this node is a cross-community bridge._