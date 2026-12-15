# Graph Report - Maga_Makeup_Management_Software  (2026-12-15)

## Corpus Check
- 228 files · ~120,980 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 8 file(s) not represented in the graph (top: (none) 5, .mdc 1, .example 1)

## Summary
- 2638 nodes · 7337 edges · 110 communities (94 shown, 16 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 152 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `574cb755`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- routers/clientes.py
- test_compras.py
- servicios/despacho.py
- main.py
- cn
- inicio-por-rol.tsx
- test_hu04_cuota_inicial.py
- test_hu13_deudores.py
- Guía de diseño de la interfaz
- steps
- test_hu01_pedidos.py
- get_session
- estado_cuenta_pdf.py
- test_auth.py
- test_hu03_calcular_total.py
- db
- compilerOptions
- servicios/cartera.py
- api.ts
- test_cartera.py
- components.json
- modelos/__init__.py
- Contexto del proyecto Maga Make Up
- package.json
- formatearPesos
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
- routers/productos.py
- 0001 · Stack: Next.js + FastAPI + Supabase en un solo proyecto de Vercel
- 0003 · Inicio de sesión propio con número de documento y clave
- Maga Make Up · Gestión de pedidos y estados de cuenta
- Instrucciones para GitHub Copilot
- vercel.json
- pnpm-workspace.yaml
- estado_de_cuenta_pdf
- .claude/CLAUDE.md
- formatearPesos
- maga-makeup-api
- test_clientes_seccion.py
- cargar_demo
- Reglas para Windsurf
- servicios/compras.py
- test_inventario.py
- api/conftest.py
- GEMINI.md · Reglas para Gemini
- test_hu08_despacho.py
- ErrorAlmacen
- test_pedido.py
- hash_password
- test_hu02_verificar_inventario.py
- test_hu01_clientes.py
- lucide-react
- lista-inventario.tsx
- reglas/proveedor.py
- test_inventario_productos.py
- error
- cuota_inicial.py
- servicios/pedidos.py
- Backlog por sprint
- schemas/pedidos.py
- proxy.ts
- routers/cartera.py
- DetallePedido
- 0004 · Ids enteros que suben de uno en uno
- _add_user
- cuota_inicial.py
- servicios/proveedores.py
- test_hu04_cuota_inicial.py
- test_hu06_proveedores.py
- test_demo_sprint1.py
- test_hu05_autorizacion.py
- update_password
- test_autorizacion.py
- detalle-pedido.tsx
- texto_opcional
- tokens.py
- servicios/inicio.py
- test_hu15_estado_cuenta_actualizado.py
- require_role
- servicios/cartera.py
- .check_telefono
- servicios/auth.py
- test_hu01_clientes.py
- Modelo de datos (propuesta inicial)

## God Nodes (most connected - your core abstractions)
1. `cn()` - 81 edges
2. `get_session()` - 63 edges
3. `error()` - 48 edges
4. `formatearPesos()` - 48 edges
5. `react` - 41 edges
6. `Pedido` - 39 edges
7. `Producto` - 38 edges
8. `User` - 37 edges
9. `lucide-react` - 37 edges
10. `Nota()` - 36 edges

## Surprising Connections (you probably didn't know these)
- `Sprint 1 · 27 nov – 2 dic 2026` --references--> `al_cambiar_estado()`  [INFERRED]
  docs/backlog.md → backend/servicios/cartera.py
- `Decisión` --references--> `Id`  [INFERRED]
  docs/decisiones/0004-ids-enteros.md → src/lib/api.ts
- `Despliegue en Vercel` --references--> `main()`  [INFERRED]
  docs/arquitectura.md → backend/scripts/create_user.py
- `Registrar proveedor (HU06)` --references--> `current_user()`  [INFERRED]
  docs/arquitectura.md → backend/auth.py
- `Cartera: generación de la deuda (HU10)` --references--> `current_user()`  [INFERRED]
  docs/arquitectura.md → backend/auth.py

## Import Cycles
- None detected.

## Communities (110 total, 16 thin omitted)

### Community 0 - "routers/clientes.py"
Cohesion: 0.06
Nodes (17): actualizar_cliente(), buscar_cliente(), buscar_clientes(), listar_clientes(), registrar_cliente(), ver_cliente(), registrar_manejadores(), ClienteEnLista (+9 more)

### Community 1 - "test_compras.py"
Cohesion: 0.11
Nodes (23): error_en_linea_de_llegada(), estado_tras_llegada(), LineaLlegada, llegada_vacia(), primer_repetido(), total_compra(), unidades_faltantes(), unidades_que_suben() (+15 more)

### Community 2 - "servicios/despacho.py"
Cohesion: 0.06
Nodes (37): condiciones_faltantes(), costo_envio_del_pedido(), envio_que_paga_el_cliente(), estado_tras_despacho(), Faltante, LineaDespacho, listo_para_despachar(), nombre_estado() (+29 more)

### Community 3 - "main.py"
Cohesion: 0.20
Nodes (28): _campos(), _compra(), _existencia(), _llegada(), _proveedor_id(), test_hu07_compra_con_proveedor_o_producto_que_no_existe(), test_hu07_compra_no_repite_productos(), test_hu07_compra_que_no_existe() (+20 more)

### Community 4 - "cn"
Cohesion: 0.07
Nodes (39): Busqueda, FormularioCliente(), cambiar(), texto(), Errores, Linea, MENSAJES, Vista (+31 more)

### Community 5 - "inicio-por-rol.tsx"
Cohesion: 0.10
Nodes (31): HomePage(), ApiStatus(), State, Accion, Carga, DemoSprint1(), cargar(), QUE_MUESTRA (+23 more)

### Community 6 - "test_hu04_cuota_inicial.py"
Cohesion: 0.10
Nodes (14): AjusteInventario, ErrorCampo, ajustar_existencia(), _ajuste_a_salida(), buscar_productos(), cambiar_activo(), crear_producto(), _duplicado() (+6 more)

### Community 7 - "test_hu13_deudores.py"
Cohesion: 0.24
Nodes (10): DetallePedido, _entregar(), _otra_clienta(), test_hu13_e1_deuda_en_cero_o_cerrada_no_agrega_al_cliente(), test_hu13_e1_deuda_nueva_agrega_al_cliente_con_telefono_y_saldo(), test_hu13_e2_deuda_nueva_no_duplica_al_cliente_y_suma_su_saldo(), test_hu13_e3_la_duena_tambien_consulta_la_lista(), test_hu13_e3_lista_exige_sesion() (+2 more)

### Community 8 - "Guía de diseño de la interfaz"
Cohesion: 0.07
Nodes (30): 10. Accesibilidad, 11. Movimiento, 12. Marca, 13. Lista de revisión antes de pedir review, 1. Principios, 2. Colores, 3. Tipografía, 4. Espaciado, radios y sombras (+22 more)

### Community 9 - "steps"
Cohesion: 0.10
Nodes (23): runs-on, steps, concurrency, cancel-in-progress, group, runs-on, steps, jobs (+15 more)

### Community 10 - "test_hu01_pedidos.py"
Cohesion: 0.25
Nodes (19): _campos(), _con_existencias(), _cuantos(), _pedido(), test_hu01_contado_desde_100000_si_se_guarda(), test_hu01_e1_consecutivos_crecen_de_uno_en_uno(), test_hu01_e1_credito_menor_a_100000_queda_registrado(), test_hu01_e1_domicilio_sin_direccion_usa_la_de_trabajo() (+11 more)

### Community 11 - "get_session"
Cohesion: 0.07
Nodes (14): current_user(), logged_in_user(), session_user(), to_current_user(), get_settings(), Settings, get_session(), User (+6 more)

### Community 12 - "estado_cuenta_pdf.py"
Cohesion: 0.07
Nodes (53): CompraEstadoCuenta, EstadoCuenta, _alto_texto(), _compra(), concepto_movimiento(), _dato(), _Documento, _en_colombia() (+45 more)

### Community 13 - "test_auth.py"
Cohesion: 0.29
Nodes (14): _login(), test_setup_login_document_with_letters_returns_422_with_message(), test_setup_login_empty_password_returns_422_with_message(), test_setup_login_five_failed_attempts_lock_for_15_minutes(), test_setup_login_inactive_user_cannot_log_in(), test_setup_login_logout_clears_the_cookie(), test_setup_login_me_returns_the_logged_in_user(), test_setup_login_me_without_cookie_returns_401() (+6 more)

### Community 14 - "test_hu03_calcular_total.py"
Cohesion: 0.29
Nodes (16): _calcular(), _campos(), _linea(), test_hu03_calculo_no_guarda_nada(), test_hu03_calculo_requiere_sesion(), test_hu03_calculo_valida_productos_y_cantidades(), test_hu03_e1_producto_repetido_suma_sus_cantidades(), test_hu03_e1_total_es_suma_de_cantidad_por_valor_unitario() (+8 more)

### Community 15 - "db"
Cohesion: 0.12
Nodes (16): environment, healthcheck, image, ports, volumes, POSTGRES_DB, POSTGRES_PASSWORD, POSTGRES_USER (+8 more)

### Community 16 - "compilerOptions"
Cohesion: 0.11
Nodes (18): compilerOptions, allowJs, esModuleInterop, incremental, isolatedModules, jsx, lib, module (+10 more)

### Community 17 - "servicios/cartera.py"
Cohesion: 0.12
Nodes (14): a_lista(), al_cambiar_estado(), cargar_envio_a_deuda(), _cliente(), _cliente_y_deudas(), _deuda_del_pedido(), deudas_de_cliente(), _en_utc() (+6 more)

### Community 18 - "api.ts"
Cohesion: 0.05
Nodes (51): TEXTOS, TONOS, Errores, MENSAJES, COMPRAS, ESTADOS, INVENTARIO, Inventario (+43 more)

### Community 19 - "test_cartera.py"
Cohesion: 0.05
Nodes (39): deuda_saldada(), es_cargo(), es_deudor(), genera_deuda(), medio_valido(), momento_de_deuda(), Movimiento, movimientos_con_saldo() (+31 more)

### Community 20 - "components.json"
Cohesion: 0.11
Nodes (17): aliases, components, hooks, lib, ui, utils, iconLibrary, rsc (+9 more)

### Community 21 - "modelos/__init__.py"
Cohesion: 0.09
Nodes (21): Base, Abono, Cliente, Compra, DetalleCompra, Deuda, Pago, Pedido (+13 more)

### Community 22 - "Contexto del proyecto Maga Make Up"
Cohesion: 0.12
Nodes (17): 10. El equipo, 11. Fuentes y vigencia, 1. El negocio, 2. El problema, 3. La solución (modelo verbal de la solución), 4. Actores y roles, 5. Ciclo de vida de un pedido, 6. Reglas de negocio (+9 more)

### Community 23 - "package.json"
Cohesion: 0.14
Nodes (19): devDependencies, concurrently@10.0.7, tailwindcss@4.3.3, @tailwindcss/turbopack@4.3.3, @types/node@^20, @types/react@^19, @types/react-dom@^19, typescript@^5 (+11 more)

### Community 24 - "formatearPesos"
Cohesion: 0.06
Nodes (50): ClientesPage(), metadata, metadata, PedidosPage(), Carga, coincide(), Filtro, ListaClientes() (+42 more)

### Community 25 - "cuota_inicial.py"
Cohesion: 0.25
Nodes (19): _cambiar(), _cuantas(), _pedido(), test_hu10_cliente_inexistente_responde_404(), test_hu10_deudas_exigen_sesion(), test_hu10_e1_credito_menor_100000_genera_deuda_al_entregar(), test_hu10_e1_credito_menor_100000_no_genera_deuda_antes_de_entregar(), test_hu10_e2_credito_desde_100000_genera_deuda_al_pagar_cuota() (+11 more)

### Community 26 - "dependencies"
Cohesion: 0.14
Nodes (14): dependencies, class-variance-authority@0.7.1, clsx@2.1.1, lucide-react@^1.73.0, next@16.4.6, react@19.3.0, react-dom@19.3.0, tailwind-merge@3.7.1 (+6 more)

### Community 29 - "texto_obligatorio"
Cohesion: 0.18
Nodes (4): telefono_valido(), ClienteNuevo, validar_telefono(), texto_obligatorio()

### Community 30 - "Cómo trabajamos"
Cohesion: 0.13
Nodes (15): 1. Tomar una historia de usuario, 2. Ramas, 3. Commits, 4. Pull requests, 5. Base de datos, 6. Pruebas, 7. Trabajar con Claude, 8. Decisiones técnicas (+7 more)

### Community 31 - "Reglas de negocio"
Cohesion: 0.18
Nodes (11): Constantes, Otras reglas de los criterios de aceptación, Reglas de negocio, RN01 · Autorización por monto, RN02 · Costo de envío en devoluciones, RN03 · Costo de envío regular, RN04 · Medios de pago, RN05 · Flexibilidad de abonos (+3 more)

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
Cohesion: 0.09
Nodes (32): EstadoCuentaPage(), instant, metadata, Aviso(), Carga, Compra(), concepto(), Contenido() (+24 more)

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
Cohesion: 0.09
Nodes (31): nextConfig, next, react, ChangePasswordPage(), metadata, LoginPage(), metadata, PanelLayout() (+23 more)

### Community 42 - "historia-usuario.md"
Cohesion: 0.29
Nodes (6): Depende de, E1 · Título, Escenarios de aceptación, Historia, Notas técnicas, Reglas de negocio relacionadas

### Community 43 - "NNNN · Título corto de la decisión"
Cohesion: 0.33
Nodes (5): Alternativas consideradas, Consecuencias, Contexto, Decisión, NNNN · Título corto de la decisión

### Community 44 - "app/layout.tsx"
Cohesion: 0.29
Nodes (4): lora, metadata, poppins, viewport

### Community 45 - "routers/productos.py"
Cohesion: 0.10
Nodes (19): activar_producto(), ajustar_existencia(), buscar_productos(), desactivar_producto(), editar_producto(), historial_de_ajustes(), imagen_producto(), listar_proveedores() (+11 more)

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

### Community 55 - "formatearPesos"
Cohesion: 0.11
Nodes (21): CarteraPage(), metadata, BuscarCliente(), Cartera(), Vista, vistaDeLaUrl(), VISTAS, Carga (+13 more)

### Community 64 - "test_clientes_seccion.py"
Cohesion: 0.26
Nodes (16): _campos(), _deuda(), _otro_cliente(), _pedido(), test_clientes_e1_lista_todos_en_orden_alfabetico_con_saldo_de_deudas_abiertas(), test_clientes_e2_sin_clientes_la_lista_viene_vacia(), test_clientes_e3_ver_un_cliente_devuelve_sus_datos(), test_clientes_e4_conservar_el_mismo_telefono_no_es_conflicto() (+8 more)

### Community 65 - "cargar_demo"
Cohesion: 0.11
Nodes (7): borrar_demo(), cargar_demo(), estado_demo(), _resumen(), DemoBorrada, DemoCargada, EstadoDemo

### Community 66 - "Reglas para Windsurf"
Cohesion: 0.22
Nodes (8): 1. La rama `main` es producción, 2. Antes de escribir código, 3. Base de datos, 4. Secretos, datos y WhatsApp, 5. Antes de abrir el PR, 6. Convenciones del código, 7. Límites, Reglas para Windsurf

### Community 67 - "servicios/compras.py"
Cohesion: 0.08
Nodes (17): listar_compras(), registrar_compra(), registrar_llegada(), ver_compra(), CompraNueva, CompraSalida, LineaCompraSalida, LlegadaNueva (+9 more)

### Community 68 - "test_inventario.py"
Cohesion: 0.13
Nodes (22): DisponibilidadLinea, error_en_ajuste(), esta_agotado(), esta_disponible(), ItemInventario, unidades_faltantes(), verificar_inventario(), verificar_linea() (+14 more)

### Community 69 - "api/conftest.py"
Cohesion: 0.19
Nodes (4): _cuota_inicial(), _id_obligatorio(), PedidoNuevo, error()

### Community 70 - "GEMINI.md · Reglas para Gemini"
Cohesion: 0.25
Nodes (8): 1. La rama `main` es producción, 2. Antes de escribir código, 3. Base de datos, 4. Secretos, datos y WhatsApp, 5. Antes de abrir el PR, 6. Convenciones del código, 7. Límites, GEMINI.md · Reglas para Gemini

### Community 71 - "test_hu08_despacho.py"
Cohesion: 0.20
Nodes (29): _bodega(), _caro(), _domicilio(), labial(), _pedido(), polvo(), test_hu08_e1_asignar_repartidor(), test_hu08_e1_credito_desde_100000_suma_el_envio_a_la_deuda() (+21 more)

### Community 72 - "ErrorAlmacen"
Cohesion: 0.21
Nodes (3): ErrorAlmacen, AlmacenLocal, AlmacenSupabase

### Community 73 - "test_pedido.py"
Cohesion: 0.09
Nodes (22): abono_mayor_que_saldo(), _pesos(), agrupar_lineas(), calcular_total(), cuota_inicial_valida(), estado_inicial(), estado_pago_inicial(), LineaPedido (+14 more)

### Community 74 - "hash_password"
Cohesion: 0.13
Nodes (12): get_engine(), normalize_url(), main(), is_valid_document(), normalize_document(), hash_password(), verify_password(), test_setup_users_migration_creates_three_accounts_with_temporary_password() (+4 more)

### Community 75 - "test_hu02_verificar_inventario.py"
Cohesion: 0.21
Nodes (17): _linea(), _pedido(), test_hu02_consultar_inventario_requiere_sesion(), test_hu02_e1_e2_calculo_previo_muestra_existencias_sin_guardar(), test_hu02_e1_existencias_suficientes_marca_disponible_y_no_requiere_compra(), test_hu02_e1_lista_de_pedidos_muestra_que_no_requiere_compra(), test_hu02_e2_existencia_menor_muestra_existencia_y_faltantes_y_requiere_compra(), test_hu02_e2_filtro_de_pedidos_que_requieren_compra() (+9 more)

### Community 76 - "test_hu01_clientes.py"
Cohesion: 0.08
Nodes (37): ComprasPage(), metadata, Chip(), CampoCantidad(), Abierta, Carga, Filtro, FILTROS (+29 more)

### Community 77 - "lucide-react"
Cohesion: 0.11
Nodes (30): lucide-react, metadata, ProveedoresPage(), Carga, Dato(), PanelCliente(), Vista, BadgeInventario() (+22 more)

### Community 78 - "lista-inventario.tsx"
Cohesion: 0.11
Nodes (18): InventarioPage(), metadata, Carga, estadoDe(), Filtro, ListaInventario(), accion(), ajustado() (+10 more)

### Community 79 - "reglas/proveedor.py"
Cohesion: 0.13
Nodes (10): normalizar_telefono(), error_en_productos_ofrecidos(), normalizar_telefono_proveedor(), productos_que_quedarian_sin_precio(), telefono_proveedor_valido(), test_hu01_e4_telefono_se_normaliza_y_valida(), test_hu06_e1_productos_que_ofrece_son_opcionales_y_sin_repetir(), test_hu06_e2_telefono_se_normaliza_para_detectar_duplicados() (+2 more)

### Community 80 - "test_inventario_productos.py"
Cohesion: 0.06
Nodes (40): almacen(), AlmacenEnMemoria, cliente(), contador(), duena(), productos(), _campos(), test_hu01_busca_productos_por_nombre_o_marca() (+32 more)

### Community 81 - "error"
Cohesion: 0.13
Nodes (9): tipo_real_de_imagen(), AjusteNuevo, _DatosProducto, _leer_imagen(), _precio_compra(), PrecioProveedor, ProductoEditado, ProductoNuevo (+1 more)

### Community 82 - "cuota_inicial.py"
Cohesion: 0.10
Nodes (17): fecha_pago_valida(), medio_valido(), pago_cuota_completo(), requiere_comprobante(), puede_fijar_cuota(), PagoCuotaSalida, PagoSalida, _fecha_del_pago() (+9 more)

### Community 83 - "servicios/pedidos.py"
Cohesion: 0.23
Nodes (10): LineaSalida, a_lista(), a_salida(), _aviso_compra(), _cliente(), crear_pedido(), listar_pedidos(), obtener_pedido() (+2 more)

### Community 84 - "Backlog por sprint"
Cohesion: 0.40
Nodes (5): Backlog por sprint, Fuera del backlog actual, Sprint 1 · 27 nov – 2 dic 2026, Sprint 2 · 3 – 9 dic 2026, Sprint 3 · 10 – 15 dic 2026

### Community 85 - "schemas/pedidos.py"
Cohesion: 0.10
Nodes (15): calcular_pedido(), fijar_cuota_inicial(), listar_pedidos(), registrar_pago_cuota_inicial(), registrar_pedido(), CalculoPedido, CuotaInicialNueva, LineaCalculada (+7 more)

### Community 87 - "routers/cartera.py"
Cohesion: 0.10
Nodes (6): deudas_de_cliente(), estado_de_cuenta(), estado_de_cuenta_pdf(), lista_deudores(), listar_deudas(), registrar_abono()

### Community 88 - "DetallePedido"
Cohesion: 0.31
Nodes (8): _deuda(), _pedido(), test_inicio_cartera_del_contador(), test_inicio_cuenta_pendientes_de_la_duena(), test_inicio_mismos_datos_para_duena_y_contador(), test_inicio_no_cuenta_agotados_desactivados(), test_inicio_requiere_sesion(), test_inicio_vacio_sin_datos()

### Community 89 - "0004 · Ids enteros que suben de uno en uno"
Cohesion: 0.40
Nodes (5): 0004 · Ids enteros que suben de uno en uno, Alternativas consideradas, Consecuencias, Contexto, Decisión

### Community 90 - "_add_user"
Cohesion: 0.31
Nodes (9): _add_user(), _change(), _login(), test_setup_users_admin_passes_every_role_check(), test_setup_users_change_password_requires_a_session(), test_setup_users_changing_password_unlocks_the_system(), test_setup_users_invalid_new_password_returns_422_on_the_field(), test_setup_users_temporary_password_only_allows_me_and_change() (+1 more)

### Community 91 - "cuota_inicial.py"
Cohesion: 0.17
Nodes (6): _cantidad_no_negativa(), _id(), LineaCompraNueva, LineaLlegadaNueva, _lista(), entero_obligatorio()

### Community 92 - "servicios/proveedores.py"
Cohesion: 0.06
Nodes (28): error_en_proveedores(), precio_compra_de_referencia(), vende_por_debajo_del_costo(), editar_proveedor(), listar_proveedores(), registrar_proveedor(), ver_proveedor(), ProductoOfrecidoSalida (+20 more)

### Community 93 - "test_hu04_cuota_inicial.py"
Cohesion: 0.22
Nodes (25): _cuantos(), _error(), _hoy(), _pago(), _pedido(), test_hu04_e1_cuota_en_rango_al_registrar_queda_esperando_cuota(), test_hu04_e1_cuota_pagada_ya_no_se_cambia(), test_hu04_e1_cuota_se_puede_corregir_mientras_no_se_pague() (+17 more)

### Community 94 - "test_hu06_proveedores.py"
Cohesion: 0.26
Nodes (18): _campos(), _cuantos(), test_hu06_contador_tambien_puede_registrar(), test_hu06_detalle_y_404(), test_hu06_e1_fijo_de_medellin_es_valido(), test_hu06_e1_guarda_productos_que_ofrece(), test_hu06_e1_registro_exitoso_aparece_en_listado(), test_hu06_e2_telefono_duplicado_no_se_guarda() (+10 more)

### Community 95 - "test_demo_sprint1.py"
Cohesion: 0.21
Nodes (15): admin(), _contar(), _estado_de_cuenta(), test_demo_borra_tambien_la_version_con_etiqueta(), test_demo_borrar_quita_solo_lo_de_demostracion(), test_demo_borrar_sin_datos_no_hace_nada(), test_demo_carga_clientes_pedidos_y_deudas(), test_demo_deja_cada_escenario_de_hu10_y_hu11() (+7 more)

### Community 96 - "test_hu05_autorizacion.py"
Cohesion: 0.26
Nodes (19): _compras(), _crear(), _credito_esperando_cuota(), _proveedor(), _rubor(), test_hu05_e1_contado_que_requiere_compra_queda_autorizado(), test_hu05_e1_credito_menor_a_100000_que_requiere_compra_queda_autorizado(), test_hu05_e1_las_compras_aparecen_en_compras_por_recibir() (+11 more)

### Community 97 - "update_password"
Cohesion: 0.14
Nodes (8): _field_error(), login(), logout(), me(), _set_session_cookie(), update_password(), ChangePasswordRequest, LoginRequest

### Community 98 - "test_autorizacion.py"
Cohesion: 0.17
Nodes (18): agrupar_por_proveedor(), aviso_autorizacion(), aviso_sin_proveedor(), Faltante, LineaCompra, PrecioProveedor, proveedor_mas_barato(), puede_autorizar() (+10 more)

### Community 99 - "detalle-pedido.tsx"
Cohesion: 0.16
Nodes (17): Nota(), aCampoFecha(), Campos, Carga, Dato(), DatosEntrega(), Despacho(), DetallePedido() (+9 more)

### Community 101 - "tokens.py"
Cohesion: 0.18
Nodes (8): create_token(), InvalidToken, password_fingerprint(), read_token(), _secret(), test_setup_ids_old_session_with_uuid_user_id_is_rejected(), test_setup_ids_session_token_carries_the_integer_user_id(), test_setup_login_short_secret_cannot_sign_tokens()

### Community 102 - "servicios/inicio.py"
Cohesion: 0.06
Nodes (40): saldo_cliente(), compra_por_recibir(), contado_sin_pagar(), cuota_inicial_por_fijar(), deuda_antigua(), dias_desde(), esperando_cuota_inicial(), inicio_de_quincena() (+32 more)

### Community 103 - "test_hu15_estado_cuenta_actualizado.py"
Cohesion: 0.29
Nodes (9): _abono(), _deuda(), _movimientos(), test_hu15_e1_abono_aparece_con_el_nuevo_saldo(), test_hu15_e2_compra_con_cuota_inicial_muestra_la_cuota_como_movimiento(), test_hu15_e2_nueva_deuda_se_incluye_y_suma_al_saldo_total(), test_hu15_e3_cliente_sin_deudas_no_tiene_movimientos(), test_hu15_e3_compras_y_abonos_se_ordenan_por_fecha() (+1 more)

### Community 104 - "require_role"
Cohesion: 0.13
Nodes (11): require_role(), owner_only_route(), Arquitectura, Autenticación y permisos, Decisiones pendientes, Demostración del sprint 1 (no es una HU), Despliegue en Vercel, Enrutamiento (+3 more)

### Community 105 - "servicios/cartera.py"
Cohesion: 0.09
Nodes (15): AbonoNuevo, AbonoRegistrado, AbonoSalida, DeudaEnLista, DeudaSalida, DeudasCliente, Deudor, MovimientoEstadoCuenta (+7 more)

### Community 107 - "servicios/auth.py"
Cohesion: 0.25
Nodes (8): needs_rehash(), _as_utc(), authenticate(), change_password(), InvalidCredentials, SamePassword, UserLocked, WrongCurrentPassword

### Community 108 - "test_hu01_clientes.py"
Cohesion: 0.27
Nodes (10): _campos(), test_hu01_cliente_exige_nombre_y_direcciones(), test_hu01_clientes_exige_sesion(), test_hu01_e3_busca_cliente_existente_por_telefono_con_espacios(), test_hu01_e3_registra_cliente_nuevo_y_queda_disponible(), test_hu01_e3_telefono_inexistente_avisa_que_el_cliente_no_existe(), test_hu01_e4_cliente_sin_campo_telefono_no_se_guarda(), test_hu01_e4_cliente_sin_telefono_no_se_guarda() (+2 more)

### Community 109 - "Modelo de datos (propuesta inicial)"
Cohesion: 0.50
Nodes (4): Cartera: generación de la deuda (HU10), Lista de deudores (HU13), Modelo de datos (propuesta inicial), Registrar proveedor (HU06)

## Knowledge Gaps
- **3 isolated node(s):** `ADR-0003`, `ADR-0003`, `maga-makeup-api`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 938 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Estados del pedido` connect `servicios/inicio.py` to `require_role`?**
  _High betweenness centrality (0.265) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `error()` (e.g. with `login()` and `update_password()`) actually correct?**
  _`error()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0003`, `ADR-0003`, `maga-makeup-api` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `routers/clientes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06328320802005012 - nodes in this community are weakly interconnected._
- **Why does `Estados de la compra` connect `servicios/inicio.py` to `test_hu01_clientes.py`?**
  _High betweenness centrality (0.262) - this node is a cross-community bridge._
- **Should `test_compras.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10810810810810811 - nodes in this community are weakly interconnected._
- **Why does `BadgeCompra()` connect `test_hu01_clientes.py` to `Guía de diseño de la interfaz`, `cn`, `api.ts`, `servicios/inicio.py`?**
  _High betweenness centrality (0.258) - this node is a cross-community bridge._