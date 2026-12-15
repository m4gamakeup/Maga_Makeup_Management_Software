# Graph Report - Maga_Makeup_Management_Software  (2026-12-15)

## Corpus Check
- 184 files · ~85,308 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 8 file(s) not represented in the graph (top: (none) 5, .mdc 1, .example 1)

## Summary
- 1853 nodes · 4793 edges · 93 communities (77 shown, 16 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 171 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `a4699af2`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- routers/clientes.py
- servicios/auth.py
- routers/auth.py
- main.py
- lista-inventario.tsx
- api.ts
- servicios/productos.py
- inicio-por-rol.tsx
- Guía de diseño de la interfaz
- steps
- test_hu01_pedidos.py
- get_session
- test_hu11_estado_cuenta.py
- test_auth.py
- test_hu03_calcular_total.py
- db
- compilerOptions
- test_hu10_deudas.py
- test_hu04_cuota_inicial.py
- servicios/clientes.py
- components.json
- servicios/cartera.py
- Contexto del proyecto Maga Make Up
- package.json
- lista-pedidos.tsx
- cuota_inicial.py
- dependencies
- engines
- error
- Cómo trabajamos
- Reglas de negocio
- db-reset.mjs
- eslint.config.mjs
- CLAUDE.md
- scripts
- estado-cuenta.tsx
- test_security.py
- 0002 · WhatsApp con la Cloud API de Meta
- Cuándo usar cada una
- pull_request_template.md
- cn
- historia-usuario.md
- NNNN · Título corto de la decisión
- app/layout.tsx
- tokens.py
- 0001 · Stack: Next.js + FastAPI + Supabase en un solo proyecto de Vercel
- 0003 · Inicio de sesión propio con número de documento y clave
- Maga Make Up · Gestión de pedidos y estados de cuenta
- Instrucciones para GitHub Copilot
- vercel.json
- pnpm-workspace.yaml
- AGENTS.md · Reglas para agentes de IA
- .claude/CLAUDE.md
- panel-cliente.tsx
- maga-makeup-api
- test_clientes_seccion.py
- routers/demo.py
- Reglas para Windsurf
- nuevo-pedido.tsx
- test_inventario.py
- lista-clientes.tsx
- GEMINI.md · Reglas para Gemini
- servicios/inicio.py
- imagenes.py
- test_pedido.py
- test_demo_sprint1.py
- test_hu02_verificar_inventario.py
- test_hu01_clientes.py
- fijar_cuota_inicial
- ListaInventario
- test_inventario_productos.py
- test_initial_users.py
- servicios/pedidos.py
- Backlog por sprint
- reglas/producto.py
- proxy.ts
- routers/cartera.py
- test_inicio_por_rol.py
- 0004 · Ids enteros que suben de uno en uno
- servicios/demo.py
- Modelo de datos (propuesta inicial)
- api/conftest.py
- require_role

## God Nodes (most connected - your core abstractions)
1. `cn()` - 59 edges
2. `get_session()` - 45 edges
3. `react` - 30 edges
4. `Cliente` - 29 edges
5. `User` - 29 edges
6. `formatearPesos()` - 29 edges
7. `Pedido` - 28 edges
8. `error()` - 28 edges
9. `lucide-react` - 28 edges
10. `current_user()` - 26 edges

## Surprising Connections (you probably didn't know these)
- `6. Convenciones del código` --references--> `current_user()`  [INFERRED]
  AGENTS.md → backend/auth.py
- `Convenciones` --references--> `current_user()`  [INFERRED]
  CLAUDE.md → backend/auth.py
- `Stack y comandos` --references--> `current_user()`  [INFERRED]
  CLAUDE.md → backend/auth.py
- `Cartera: generación de la deuda (HU10)` --references--> `current_user()`  [INFERRED]
  docs/arquitectura.md → backend/auth.py
- `6. Convenciones del código` --references--> `current_user()`  [INFERRED]
  GEMINI.md → backend/auth.py

## Import Cycles
- None detected.

## Communities (93 total, 16 thin omitted)

### Community 0 - "routers/clientes.py"
Cohesion: 0.17
Nodes (8): actualizar_cliente(), buscar_cliente(), buscar_clientes(), listar_clientes(), registrar_cliente(), ver_cliente(), ClienteEnLista, ClienteSalida

### Community 1 - "servicios/auth.py"
Cohesion: 0.18
Nodes (11): hash_password(), needs_rehash(), verify_password(), _as_utc(), authenticate(), change_password(), InvalidCredentials, SamePassword (+3 more)

### Community 2 - "routers/auth.py"
Cohesion: 0.10
Nodes (15): current_user(), logged_in_user(), session_user(), to_current_user(), _field_error(), login(), logout(), me() (+7 more)

### Community 4 - "lista-inventario.tsx"
Cohesion: 0.07
Nodes (34): claseBoton, claseCampoError, Errores, MENSAJES, MOTIVOS, Carga, Filtro, Panel (+26 more)

### Community 5 - "api.ts"
Cohesion: 0.08
Nodes (27): TEXTOS, TONOS, Abono, AjusteNuevo, ApiError, Archivo, ClienteResumen, DemoBorrada (+19 more)

### Community 6 - "servicios/productos.py"
Cohesion: 0.08
Nodes (19): ProductoProveedor, registrar_manejadores(), cargar_demo(), Conflicto, ErrorCampo, NoEncontrado, ajustar_existencia(), _ajuste_a_salida() (+11 more)

### Community 7 - "inicio-por-rol.tsx"
Cohesion: 0.12
Nodes (26): HomePage(), ApiStatus(), Accion, Carga, DemoSprint1(), cargar(), QUE_MUESTRA, Atencion() (+18 more)

### Community 8 - "Guía de diseño de la interfaz"
Cohesion: 0.07
Nodes (27): 10. Accesibilidad, 11. Movimiento, 12. Marca, 13. Lista de revisión antes de pedir review, 1. Principios, 2. Colores, 3. Tipografía, 4. Espaciado, radios y sombras (+19 more)

### Community 9 - "steps"
Cohesion: 0.10
Nodes (23): runs-on, steps, concurrency, cancel-in-progress, group, runs-on, steps, jobs (+15 more)

### Community 10 - "test_hu01_pedidos.py"
Cohesion: 0.27
Nodes (18): _campos(), _cuantos(), _pedido(), test_hu01_contado_desde_100000_si_se_guarda(), test_hu01_e1_consecutivos_crecen_de_uno_en_uno(), test_hu01_e1_credito_menor_a_100000_queda_registrado(), test_hu01_e1_domicilio_sin_direccion_usa_la_de_trabajo(), test_hu01_e1_pedido_de_contado_queda_registrado_con_consecutivo() (+10 more)

### Community 11 - "get_session"
Cohesion: 0.12
Nodes (18): get_session(), activar_producto(), ajustar_existencia(), buscar_productos(), desactivar_producto(), editar_producto(), historial_de_ajustes(), imagen_producto() (+10 more)

### Community 12 - "test_hu11_estado_cuenta.py"
Cohesion: 0.07
Nodes (51): AbonoSalida, CompraEstadoCuenta, EstadoCuenta, _alto_texto(), _compra(), _dato(), _Documento, _en_colombia() (+43 more)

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

### Community 17 - "test_hu10_deudas.py"
Cohesion: 0.05
Nodes (56): genera_deuda(), momento_de_deuda(), saldo_inicial(), situacion_estado_cuenta(), valor_compra(), envio_a_cargo_del_cliente(), envio_cargado_al_cliente(), DeudaSalida (+48 more)

### Community 18 - "test_hu04_cuota_inicial.py"
Cohesion: 0.22
Nodes (25): _cuantos(), _error(), _hoy(), _pago(), _pedido(), test_hu04_e1_cuota_en_rango_al_registrar_queda_esperando_cuota(), test_hu04_e1_cuota_pagada_ya_no_se_cambia(), test_hu04_e1_cuota_se_puede_corregir_mientras_no_se_pague() (+17 more)

### Community 19 - "servicios/clientes.py"
Cohesion: 0.16
Nodes (8): saldo_cliente(), _saldo_total(), actualizar_cliente(), buscar(), buscar_por_telefono(), crear_cliente(), listar_con_saldo(), obtener()

### Community 20 - "components.json"
Cohesion: 0.11
Nodes (17): aliases, components, hooks, lib, ui, utils, iconLibrary, rsc (+9 more)

### Community 21 - "servicios/cartera.py"
Cohesion: 0.14
Nodes (12): Base, Cliente, Deuda, DetallePedido, Pedido, AjusteInventario, Producto, Proveedor (+4 more)

### Community 22 - "Contexto del proyecto Maga Make Up"
Cohesion: 0.12
Nodes (17): 10. El equipo, 11. Fuentes y vigencia, 1. El negocio, 2. El problema, 3. La solución (modelo verbal de la solución), 4. Actores y roles, 5. Ciclo de vida de un pedido, 6. Reglas de negocio (+9 more)

### Community 23 - "package.json"
Cohesion: 0.14
Nodes (19): devDependencies, concurrently@10.0.7, tailwindcss@4.3.3, @tailwindcss/turbopack@4.3.3, @types/node@^20, @types/react@^19, @types/react-dom@^19, typescript@^5 (+11 more)

### Community 24 - "lista-pedidos.tsx"
Cohesion: 0.11
Nodes (28): metadata, PedidosPage(), BadgeInventario(), ESTADOS, INVENTARIO, Inventario, nombreEstado(), Tono (+20 more)

### Community 25 - "cuota_inicial.py"
Cohesion: 0.11
Nodes (14): Pago, fecha_pago_valida(), medio_valido(), pago_cuota_completo(), requiere_comprobante(), _fecha_del_pago(), fijar_cuota_inicial(), _pedido() (+6 more)

### Community 26 - "dependencies"
Cohesion: 0.14
Nodes (14): dependencies, class-variance-authority@0.7.1, clsx@2.1.1, lucide-react@^1.73.0, next@16.4.6, react@19.3.0, react-dom@19.3.0, tailwind-merge@3.7.1 (+6 more)

### Community 29 - "error"
Cohesion: 0.06
Nodes (20): normalizar_telefono(), telefono_valido(), ClienteNuevo, validar_telefono(), _cuota_inicial(), _id_obligatorio(), PagoCuotaNuevo, PedidoNuevo (+12 more)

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
Cohesion: 0.19
Nodes (16): EstadoCuentaPage(), instant, metadata, Aviso(), Carga, Compra(), Contenido(), EsqueletoEstadoCuenta() (+8 more)

### Community 37 - "test_security.py"
Cohesion: 0.14
Nodes (8): get_engine(), normalize_url(), main(), is_valid_document(), normalize_document(), test_setup_db_supabase_url_uses_psycopg(), test_setup_login_document_is_5_to_12_digits(), test_setup_login_document_is_stripped_of_dots_and_spaces()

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
Nodes (32): lucide-react, react, ChangePasswordPage(), metadata, LoginPage(), metadata, PanelLayout(), State (+24 more)

### Community 42 - "historia-usuario.md"
Cohesion: 0.29
Nodes (6): Depende de, E1 · Título, Escenarios de aceptación, Historia, Notas técnicas, Reglas de negocio relacionadas

### Community 43 - "NNNN · Título corto de la decisión"
Cohesion: 0.33
Nodes (5): Alternativas consideradas, Consecuencias, Contexto, Decisión, NNNN · Título corto de la decisión

### Community 44 - "app/layout.tsx"
Cohesion: 0.29
Nodes (4): lora, metadata, poppins, viewport

### Community 45 - "tokens.py"
Cohesion: 0.14
Nodes (9): get_settings(), Settings, create_token(), password_fingerprint(), read_token(), _secret(), test_setup_ids_old_session_with_uuid_user_id_is_rejected(), test_setup_ids_session_token_carries_the_integer_user_id() (+1 more)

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

### Community 52 - "AGENTS.md · Reglas para agentes de IA"
Cohesion: 0.22
Nodes (9): 1. La rama `main` es producción, 2. Antes de escribir código, 3. Base de datos, 4. Secretos, datos y WhatsApp, 5. Antes de abrir el PR, 6. Convenciones del código, 7. Límites, AGENTS.md · Reglas para agentes de IA (+1 more)

### Community 55 - "panel-cliente.tsx"
Cohesion: 0.10
Nodes (27): nextConfig, next, CarteraPage(), metadata, BuscarCliente(), Busqueda, Carga, ListaDeudas() (+19 more)

### Community 64 - "test_clientes_seccion.py"
Cohesion: 0.26
Nodes (16): _campos(), _deuda(), _otro_cliente(), _pedido(), test_clientes_e1_lista_todos_en_orden_alfabetico_con_saldo_de_deudas_abiertas(), test_clientes_e2_sin_clientes_la_lista_viene_vacia(), test_clientes_e3_ver_un_cliente_devuelve_sus_datos(), test_clientes_e4_conservar_el_mismo_telefono_no_es_conflicto() (+8 more)

### Community 65 - "routers/demo.py"
Cohesion: 0.16
Nodes (8): borrar_demo(), cargar_demo(), estado_demo(), _resumen(), DemoBorrada, DemoCargada, EstadoDemo, ClienteResumen

### Community 66 - "Reglas para Windsurf"
Cohesion: 0.22
Nodes (8): 1. La rama `main` es producción, 2. Antes de escribir código, 3. Base de datos, 4. Secretos, datos y WhatsApp, 5. Antes de abrir el PR, 6. Convenciones del código, 7. Límites, Reglas para Windsurf

### Community 67 - "nuevo-pedido.tsx"
Cohesion: 0.09
Nodes (41): Errores, FormularioCliente(), cambiar(), texto(), MENSAJES, Campo(), CampoMonto(), claseCampo (+33 more)

### Community 68 - "test_inventario.py"
Cohesion: 0.14
Nodes (20): DisponibilidadLinea, error_en_ajuste(), esta_disponible(), ItemInventario, unidades_faltantes(), verificar_inventario(), verificar_linea(), test_hu02_e1_e2_disponible_solo_si_la_existencia_cubre_la_cantidad() (+12 more)

### Community 69 - "lista-clientes.tsx"
Cohesion: 0.18
Nodes (9): ClientesPage(), metadata, Carga, coincide(), Filtro, ListaClientes(), pedidoGuardado(), normalizar() (+1 more)

### Community 70 - "GEMINI.md · Reglas para Gemini"
Cohesion: 0.25
Nodes (8): 1. La rama `main` es producción, 2. Antes de escribir código, 3. Base de datos, 4. Secretos, datos y WhatsApp, 5. Antes de abrir el PR, 6. Convenciones del código, 7. Límites, GEMINI.md · Reglas para Gemini

### Community 71 - "servicios/inicio.py"
Cohesion: 0.08
Nodes (25): contado_sin_pagar(), cuota_inicial_por_fijar(), deuda_antigua(), dias_desde(), esperando_cuota_inicial(), necesita_compra(), pedido_en_curso(), esta_agotado() (+17 more)

### Community 72 - "imagenes.py"
Cohesion: 0.13
Nodes (3): ErrorAlmacen, AlmacenLocal, AlmacenSupabase

### Community 73 - "test_pedido.py"
Cohesion: 0.10
Nodes (21): agrupar_lineas(), calcular_total(), estado_inicial(), estado_pago_inicial(), LineaPedido, puede_fijar_cuota(), requiere_cuota_inicial(), tipo_real_de_imagen() (+13 more)

### Community 74 - "test_demo_sprint1.py"
Cohesion: 0.21
Nodes (15): admin(), _contar(), _estado_de_cuenta(), test_demo_borra_tambien_la_version_con_etiqueta(), test_demo_borrar_quita_solo_lo_de_demostracion(), test_demo_borrar_sin_datos_no_hace_nada(), test_demo_carga_clientes_pedidos_y_deudas(), test_demo_deja_cada_escenario_de_hu10_y_hu11() (+7 more)

### Community 75 - "test_hu02_verificar_inventario.py"
Cohesion: 0.21
Nodes (17): _linea(), _pedido(), test_hu02_consultar_inventario_requiere_sesion(), test_hu02_e1_e2_calculo_previo_muestra_existencias_sin_guardar(), test_hu02_e1_existencias_suficientes_marca_disponible_y_no_requiere_compra(), test_hu02_e1_lista_de_pedidos_muestra_que_no_requiere_compra(), test_hu02_e2_existencia_menor_muestra_existencia_y_faltantes_y_requiere_compra(), test_hu02_e2_filtro_de_pedidos_que_requieren_compra() (+9 more)

### Community 76 - "test_hu01_clientes.py"
Cohesion: 0.27
Nodes (10): _campos(), test_hu01_cliente_exige_nombre_y_direcciones(), test_hu01_clientes_exige_sesion(), test_hu01_e3_busca_cliente_existente_por_telefono_con_espacios(), test_hu01_e3_registra_cliente_nuevo_y_queda_disponible(), test_hu01_e3_telefono_inexistente_avisa_que_el_cliente_no_existe(), test_hu01_e4_cliente_sin_campo_telefono_no_se_guarda(), test_hu01_e4_cliente_sin_telefono_no_se_guarda() (+2 more)

### Community 77 - "fijar_cuota_inicial"
Cohesion: 0.16
Nodes (5): calcular_pedido(), fijar_cuota_inicial(), listar_pedidos(), registrar_pago_cuota_inicial(), registrar_pedido()

### Community 78 - "ListaInventario"
Cohesion: 0.23
Nodes (8): InventarioPage(), metadata, estadoDe(), ListaInventario(), accion(), ajustado(), cambiarActivo(), reemplazar()

### Community 80 - "test_inventario_productos.py"
Cohesion: 0.09
Nodes (35): AlmacenEnMemoria, _campos(), test_hu01_busca_productos_por_nombre_o_marca(), test_hu01_e5_imagen_que_no_es_jpg_png_ni_webp_se_rechaza(), test_hu01_e5_precios_deben_ser_mayores_a_cero(), test_hu01_e5_producto_exige_precio_de_compra_y_de_venta(), test_hu01_e5_producto_sin_imagen_no_se_guarda(), test_hu01_e5_proveedor_es_opcional_pero_debe_existir() (+27 more)

### Community 82 - "test_initial_users.py"
Cohesion: 0.35
Nodes (10): _add_user(), _change(), _login(), test_setup_users_admin_passes_every_role_check(), test_setup_users_change_password_requires_a_session(), test_setup_users_changing_password_unlocks_the_system(), test_setup_users_invalid_new_password_returns_422_on_the_field(), test_setup_users_migration_creates_three_accounts_with_temporary_password() (+2 more)

### Community 83 - "servicios/pedidos.py"
Cohesion: 0.14
Nodes (18): CalculoPedido, CuotaInicialNueva, LineaCalculada, LineaNueva, LineaSalida, PagoCuotaSalida, PagoSalida, PedidoEnLista (+10 more)

### Community 84 - "Backlog por sprint"
Cohesion: 0.40
Nodes (5): Backlog por sprint, Fuera del backlog actual, Sprint 1 · 27 nov – 2 dic 2026, Sprint 2 · 3 – 9 dic 2026, Sprint 3 · 10 – 15 dic 2026

### Community 85 - "reglas/producto.py"
Cohesion: 0.18
Nodes (9): error_en_proveedores(), precio_compra_de_referencia(), vende_por_debajo_del_costo(), test_hu01_e5_aviso_cuando_se_vende_por_debajo_del_costo(), test_inventario_e3_al_menos_un_precio(), test_inventario_e3_aviso_de_venta_bajo_costo_usa_el_precio_mas_alto(), test_inventario_e3_precio_de_referencia_es_el_mas_alto_de_los_proveedores(), test_inventario_e3_proveedores_validos() (+1 more)

### Community 87 - "routers/cartera.py"
Cohesion: 0.16
Nodes (6): deudas_de_cliente(), estado_de_cuenta(), estado_de_cuenta_pdf(), listar_deudas(), DeudaEnLista, DeudasCliente

### Community 88 - "test_inicio_por_rol.py"
Cohesion: 0.31
Nodes (8): _deuda(), _pedido(), test_inicio_cartera_del_contador(), test_inicio_cuenta_pendientes_de_la_duena(), test_inicio_mismos_datos_para_duena_y_contador(), test_inicio_no_cuenta_agotados_desactivados(), test_inicio_requiere_sesion(), test_inicio_vacio_sin_datos()

### Community 89 - "0004 · Ids enteros que suben de uno en uno"
Cohesion: 0.40
Nodes (5): 0004 · Ids enteros que suben de uno en uno, Alternativas consideradas, Consecuencias, Contexto, Decisión

### Community 90 - "servicios/demo.py"
Cohesion: 0.16
Nodes (8): borrar_demo(), ClienteCargado, _ClienteDemo, demo_cargada(), _imagen_png(), _ProductoDemo, ResultadoBorrado, ResultadoDemo

### Community 91 - "Modelo de datos (propuesta inicial)"
Cohesion: 0.22
Nodes (8): cuota_inicial_valida(), test_rn01_cuota_inicial_entre_10000_y_100000(), Calcular total (HU03), Cartera: generación de la deuda (HU10), Cuota inicial (HU04), Modelo de datos (propuesta inicial), Sección Clientes (no es una HU), Verificar inventario (HU02)

### Community 93 - "api/conftest.py"
Cohesion: 0.24
Nodes (5): almacen(), cliente(), contador(), duena(), productos()

### Community 94 - "require_role"
Cohesion: 0.13
Nodes (11): require_role(), owner_only_route(), Arquitectura, Autenticación y permisos, Decisiones pendientes, Demostración del sprint 1 (no es una HU), Despliegue en Vercel, Enrutamiento (+3 more)

## Knowledge Gaps
- **3 isolated node(s):** `maga-makeup-api`, `ADR-0003`, `ADR-0003`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 683 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `6. Componentes` connect `Guía de diseño de la interfaz` to `servicios/inicio.py`?**
  _High betweenness centrality (0.321) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Cliente` (e.g. with `Deuda` and `Pedido`) actually correct?**
  _`Cliente` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maga-makeup-api`, `ADR-0003`, `ADR-0003` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `routers/auth.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09565217391304348 - nodes in this community are weakly interconnected._
- **Why does `Badges de estado del pedido` connect `servicios/inicio.py` to `Guía de diseño de la interfaz`?**
  _High betweenness centrality (0.314) - this node is a cross-community bridge._
- **Should `lista-inventario.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.07030527289546716 - nodes in this community are weakly interconnected._
- **Why does `Badges de inventario` connect `Guía de diseño de la interfaz` to `lista-pedidos.tsx`?**
  _High betweenness centrality (0.284) - this node is a cross-community bridge._