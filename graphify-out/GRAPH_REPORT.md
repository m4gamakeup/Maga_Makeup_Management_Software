# Graph Report - maga_makeup_management_software  (2026-12-14)

## Corpus Check
- 185 files · ~87,466 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 8 file(s) not represented in the graph (top: (none) 5, .mdc 1, .example 1)

## Summary
- 1899 nodes · 4937 edges · 96 communities (79 shown, 17 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 171 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `a4699af2`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- routers/clientes.py
- routers/auth.py
- backend/auth.py
- servicios/despacho.py
- api.ts
- nuevo-pedido.tsx
- servicios/productos.py
- lista-pedidos.tsx
- Guía de diseño de la interfaz
- steps
- test_hu01_pedidos.py
- servicios/cartera.py
- deudas_de_cliente
- test_auth.py
- test_hu03_calcular_total.py
- servicios/productos.py
- compilerOptions
- test_cartera.py
- servicios/inicio.py
- current_user
- components.json
- modelos/__init__.py
- Contexto del proyecto Maga Make Up
- devDependencies
- lista-pedidos.tsx
- test_hu10_deudas.py
- dependencies
- package.json
- test_hu01_clientes.py
- Cómo trabajamos
- Reglas de negocio
- migrate.mjs
- UUID
- CLAUDE.md
- scripts
- estado-cuenta.tsx
- servicios/auth.py
- 0002 · WhatsApp con la Cloud API de Meta
- Cuándo usar cada una
- pull_request_template.md
- nuevo-pedido.tsx
- historia-usuario.md
- NNNN · Título corto de la decisión
- app/layout.tsx
- backend/auth.py
- 0001 · Stack: Next.js + FastAPI + Supabase en un solo proyecto de Vercel
- 0003 · Inicio de sesión propio con número de documento y clave
- Maga Make Up · Gestión de pedidos y estados de cuenta
- lista-deudas.tsx
- vercel.json
- pnpm-workspace.yaml
- estado_de_cuenta_pdf
- .claude/CLAUDE.md
- test_auth.py
- maga-makeup-api
- test_clientes_seccion.py
- test_hu08_despacho.py
- test_initial_users.py
- detalle-pedido.tsx
- servicios/auth.py
- require_role
- buscar_cliente
- session-panel.tsx
- ErrorAlmacen
- test_pedido.py
- supabase@3.2.0
- test_hu02_verificar_inventario.py
- reglas/producto.py
- get_session
- nuevo-pedido.tsx
- require_role
- test_inventario_productos.py
- schemas/productos.py
- test_initial_users.py
- servicios/pedidos.py
- Backlog por sprint
- al_cambiar_estado
- proxy.ts
- viewport
- test_inicio_por_rol.py
- 0004 · Ids enteros que suben de uno en uno
- servicios/demo.py
- buscar_productos
- _crear_pedido
- config.py
- AlmacenImagenes
- api/conftest.py

## God Nodes (most connected - your core abstractions)
1. `cn()` - 57 edges
2. `get_session()` - 49 edges
3. `error()` - 32 edges
4. `react` - 30 edges
5. `lucide-react` - 28 edges
6. `User` - 27 edges
7. `formatearPesos()` - 27 edges
8. `_pedido()` - 25 edges
9. `Cliente` - 25 edges
10. `current_user()` - 25 edges

## Surprising Connections (you probably didn't know these)
- `Decisión` --references--> `Id`  [INFERRED]
  docs/decisiones/0004-ids-enteros.md → src/lib/api.ts
- `Despliegue en Vercel` --references--> `main()`  [INFERRED]
  docs/arquitectura.md → backend/scripts/create_user.py
- `Cartera: generación de la deuda (HU10)` --references--> `current_user()`  [INFERRED]
  docs/arquitectura.md → backend/auth.py
- `Badges de inventario` --references--> `BadgeInventario()`  [INFERRED]
  docs/diseno.md → src/components/estado-pedido.tsx
- `7. Dinero, fechas y textos` --references--> `formatearFechaHora()`  [INFERRED]
  docs/diseno.md → src/lib/formato.ts

## Import Cycles
- None detected.

## Communities (96 total, 17 thin omitted)

### Community 0 - "routers/clientes.py"
Cohesion: 0.06
Nodes (23): normalizar_telefono(), telefono_valido(), actualizar_cliente(), buscar_cliente(), buscar_clientes(), listar_clientes(), registrar_cliente(), ver_cliente() (+15 more)

### Community 1 - "routers/auth.py"
Cohesion: 0.14
Nodes (19): session_user(), to_current_user(), User, _field_error(), login(), logout(), me(), _set_session_cookie() (+11 more)

### Community 2 - "backend/auth.py"
Cohesion: 0.17
Nodes (3): current_user(), Health, health()

### Community 3 - "servicios/despacho.py"
Cohesion: 0.09
Nodes (31): condiciones_faltantes(), costo_envio_del_pedido(), envio_que_paga_el_cliente(), estado_tras_despacho(), Faltante, LineaDespacho, listo_para_despachar(), nombre_estado() (+23 more)

### Community 4 - "api.ts"
Cohesion: 0.11
Nodes (28): FormularioCliente(), cambiar(), texto(), Campo(), CampoMonto(), claseCampoError, ControlSegmentado(), Nota() (+20 more)

### Community 5 - "nuevo-pedido.tsx"
Cohesion: 0.06
Nodes (33): TEXTOS, TONOS, Accion, Carga, QUE_MUESTRA, Abono, Ajuste, AjusteNuevo (+25 more)

### Community 6 - "servicios/productos.py"
Cohesion: 0.12
Nodes (14): AjusteInventario, ProductoProveedor, tipo_real_de_imagen(), ajustar_existencia(), _ajuste_a_salida(), cambiar_activo(), crear_producto(), _duplicado() (+6 more)

### Community 7 - "lista-pedidos.tsx"
Cohesion: 0.15
Nodes (23): HomePage(), ApiStatus(), DemoSprint1(), cargar(), Atencion(), Carga, Esqueleto(), Indicador() (+15 more)

### Community 8 - "Guía de diseño de la interfaz"
Cohesion: 0.07
Nodes (27): 10. Accesibilidad, 11. Movimiento, 12. Marca, 13. Lista de revisión antes de pedir review, 1. Principios, 2. Colores, 3. Tipografía, 4. Espaciado, radios y sombras (+19 more)

### Community 9 - "steps"
Cohesion: 0.10
Nodes (23): runs-on, steps, concurrency, cancel-in-progress, group, runs-on, steps, jobs (+15 more)

### Community 10 - "test_hu01_pedidos.py"
Cohesion: 0.27
Nodes (18): _campos(), _cuantos(), _pedido(), test_hu01_contado_desde_100000_si_se_guarda(), test_hu01_e1_consecutivos_crecen_de_uno_en_uno(), test_hu01_e1_credito_menor_a_100000_queda_registrado(), test_hu01_e1_domicilio_sin_direccion_usa_la_de_trabajo(), test_hu01_e1_pedido_de_contado_queda_registrado_con_consecutivo() (+10 more)

### Community 11 - "servicios/cartera.py"
Cohesion: 0.21
Nodes (13): activar_producto(), ajustar_existencia(), desactivar_producto(), editar_producto(), historial_de_ajustes(), listar_proveedores(), registrar_producto(), ver_producto() (+5 more)

### Community 12 - "deudas_de_cliente"
Cohesion: 0.07
Nodes (50): estado_de_cuenta_pdf(), EstadoCuenta, _alto_texto(), _compra(), _dato(), _Documento, _en_colombia(), _encabezado() (+42 more)

### Community 13 - "test_auth.py"
Cohesion: 0.29
Nodes (14): _login(), test_setup_login_document_with_letters_returns_422_with_message(), test_setup_login_empty_password_returns_422_with_message(), test_setup_login_five_failed_attempts_lock_for_15_minutes(), test_setup_login_inactive_user_cannot_log_in(), test_setup_login_logout_clears_the_cookie(), test_setup_login_me_returns_the_logged_in_user(), test_setup_login_me_without_cookie_returns_401() (+6 more)

### Community 14 - "test_hu03_calcular_total.py"
Cohesion: 0.29
Nodes (16): _calcular(), _campos(), _linea(), test_hu03_calculo_no_guarda_nada(), test_hu03_calculo_requiere_sesion(), test_hu03_calculo_valida_productos_y_cantidades(), test_hu03_e1_producto_repetido_suma_sus_cantidades(), test_hu03_e1_total_es_suma_de_cantidad_por_valor_unitario() (+8 more)

### Community 15 - "servicios/productos.py"
Cohesion: 0.12
Nodes (16): environment, healthcheck, image, ports, volumes, POSTGRES_DB, POSTGRES_PASSWORD, POSTGRES_USER (+8 more)

### Community 16 - "compilerOptions"
Cohesion: 0.11
Nodes (18): compilerOptions, allowJs, esModuleInterop, incremental, isolatedModules, jsx, lib, module (+10 more)

### Community 17 - "test_cartera.py"
Cohesion: 0.15
Nodes (15): AbonoSalida, CompraEstadoCuenta, DeudaEnLista, DeudaSalida, DeudasCliente, LineaSalida, a_lista(), a_salida() (+7 more)

### Community 18 - "servicios/inicio.py"
Cohesion: 0.05
Nodes (35): contado_sin_pagar(), cuota_inicial_por_fijar(), deuda_antigua(), dias_desde(), esperando_cuota_inicial(), necesita_compra(), pedido_en_curso(), borrar_demo() (+27 more)

### Community 19 - "current_user"
Cohesion: 0.09
Nodes (23): genera_deuda(), momento_de_deuda(), saldo_cliente(), saldo_inicial(), situacion_estado_cuenta(), valor_compra(), envio_a_cargo_del_cliente(), envio_cargado_al_cliente() (+15 more)

### Community 20 - "components.json"
Cohesion: 0.11
Nodes (17): aliases, components, hooks, lib, ui, utils, iconLibrary, rsc (+9 more)

### Community 21 - "modelos/__init__.py"
Cohesion: 0.29
Nodes (5): Base, Cliente, Pedido, Producto, Proveedor

### Community 22 - "Contexto del proyecto Maga Make Up"
Cohesion: 0.12
Nodes (17): 10. El equipo, 11. Fuentes y vigencia, 1. El negocio, 2. El problema, 3. La solución (modelo verbal de la solución), 4. Actores y roles, 5. Ciclo de vida de un pedido, 6. Reglas de negocio (+9 more)

### Community 23 - "devDependencies"
Cohesion: 0.14
Nodes (19): devDependencies, concurrently@10.0.7, tailwindcss@4.3.3, @tailwindcss/turbopack@4.3.3, @types/node@^20, @types/react@^19, @types/react-dom@^19, typescript@^5 (+11 more)

### Community 24 - "lista-pedidos.tsx"
Cohesion: 0.07
Nodes (47): ClientesPage(), metadata, metadata, PedidosPage(), Chip(), Carga, coincide(), Filtro (+39 more)

### Community 25 - "test_hu10_deudas.py"
Cohesion: 0.25
Nodes (19): _cambiar(), _cuantas(), _pedido(), test_hu10_cliente_inexistente_responde_404(), test_hu10_deudas_exigen_sesion(), test_hu10_e1_credito_menor_100000_genera_deuda_al_entregar(), test_hu10_e1_credito_menor_100000_no_genera_deuda_antes_de_entregar(), test_hu10_e2_credito_desde_100000_genera_deuda_al_pagar_cuota() (+11 more)

### Community 26 - "dependencies"
Cohesion: 0.14
Nodes (14): dependencies, class-variance-authority@0.7.1, clsx@2.1.1, lucide-react@^1.73.0, next@16.4.6, react@19.3.0, react-dom@19.3.0, tailwind-merge@3.7.1 (+6 more)

### Community 29 - "test_hu01_clientes.py"
Cohesion: 0.27
Nodes (10): _campos(), test_hu01_cliente_exige_nombre_y_direcciones(), test_hu01_clientes_exige_sesion(), test_hu01_e3_busca_cliente_existente_por_telefono_con_espacios(), test_hu01_e3_registra_cliente_nuevo_y_queda_disponible(), test_hu01_e3_telefono_inexistente_avisa_que_el_cliente_no_existe(), test_hu01_e4_cliente_sin_campo_telefono_no_se_guarda(), test_hu01_e4_cliente_sin_telefono_no_se_guarda() (+2 more)

### Community 30 - "Cómo trabajamos"
Cohesion: 0.13
Nodes (15): 1. Tomar una historia de usuario, 2. Ramas, 3. Commits, 4. Pull requests, 5. Base de datos, 6. Pruebas, 7. Trabajar con Claude, 8. Decisiones técnicas (+7 more)

### Community 31 - "Reglas de negocio"
Cohesion: 0.17
Nodes (12): Constantes, Generación de la deuda (HU10), Otras reglas de los criterios de aceptación, Reglas de negocio, RN01 · Autorización por monto, RN02 · Costo de envío en devoluciones, RN03 · Costo de envío regular, RN04 · Medios de pago (+4 more)

### Community 32 - "migrate.mjs"
Cohesion: 0.11
Nodes (15): postgres@3.4.9, postgres, file, stamp, databaseUrl, LOCAL_HOSTS, migrate, ROOT (+7 more)

### Community 33 - "UUID"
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

### Community 37 - "servicios/auth.py"
Cohesion: 0.13
Nodes (11): get_engine(), normalize_url(), main(), is_valid_document(), normalize_document(), hash_password(), db(), test_setup_db_supabase_url_uses_psycopg() (+3 more)

### Community 38 - "0002 · WhatsApp con la Cloud API de Meta"
Cohesion: 0.25
Nodes (8): 0002 · WhatsApp con la Cloud API de Meta, Alternativas consideradas, Consecuencias, Contexto, Cómo funciona, Decisión, Plantillas propuestas (borrador, a aprobar en Meta), Variables de entorno (solo backend)

### Community 39 - "Cuándo usar cada una"
Cohesion: 0.25
Nodes (8): Construir la interfaz, Cuándo usar cada una, Documentar, entregar y operar, Herramientas del repositorio que no son skills, Planear y diseñar, Revisar y depurar, Skills de Claude para este proyecto, WhatsApp (Cloud API de Meta)

### Community 40 - "pull_request_template.md"
Cohesion: 0.25
Nodes (7): Base de datos, Capturas o video, Checklist, Escenarios de aceptación, Historia de usuario, Notas para quien revisa, Qué cambia

### Community 41 - "nuevo-pedido.tsx"
Cohesion: 0.08
Nodes (38): lucide-react, react, State, Errors, MESSAGES, Errores, MENSAJES, claseBoton (+30 more)

### Community 42 - "historia-usuario.md"
Cohesion: 0.29
Nodes (6): Depende de, E1 · Título, Escenarios de aceptación, Historia, Notas técnicas, Reglas de negocio relacionadas

### Community 43 - "NNNN · Título corto de la decisión"
Cohesion: 0.33
Nodes (5): Alternativas consideradas, Consecuencias, Contexto, Decisión, NNNN · Título corto de la decisión

### Community 44 - "app/layout.tsx"
Cohesion: 0.29
Nodes (4): lora, metadata, poppins, viewport

### Community 45 - "backend/auth.py"
Cohesion: 0.13
Nodes (9): logged_in_user(), create_token(), InvalidToken, password_fingerprint(), read_token(), _secret(), test_setup_ids_old_session_with_uuid_user_id_is_rejected(), test_setup_ids_session_token_carries_the_integer_user_id() (+1 more)

### Community 46 - "0001 · Stack: Next.js + FastAPI + Supabase en un solo proyecto de Vercel"
Cohesion: 0.40
Nodes (5): 0001 · Stack: Next.js + FastAPI + Supabase en un solo proyecto de Vercel, Alternativas consideradas, Consecuencias, Contexto, Decisión

### Community 47 - "0003 · Inicio de sesión propio con número de documento y clave"
Cohesion: 0.40
Nodes (5): 0003 · Inicio de sesión propio con número de documento y clave, Alternativas consideradas, Consecuencias, Contexto, Decisión

### Community 48 - "Maga Make Up · Gestión de pedidos y estados de cuenta"
Cohesion: 0.40
Nodes (5): Documentación, Maga Make Up · Gestión de pedidos y estados de cuenta, Puesta en marcha local, Roles del sistema, Stack

### Community 49 - "lista-deudas.tsx"
Cohesion: 0.22
Nodes (8): 1. La rama `main` es producción, 2. Antes de escribir código, 3. Base de datos, 4. Secretos, datos y WhatsApp, 5. Antes de abrir el PR, 6. Convenciones del código, 7. Límites, Instrucciones para GitHub Copilot

### Community 50 - "vercel.json"
Cohesion: 0.50
Nodes (3): framework, rewrites, $schema

### Community 52 - "estado_de_cuenta_pdf"
Cohesion: 0.22
Nodes (9): 1. La rama `main` es producción, 2. Antes de escribir código, 3. Base de datos, 4. Secretos, datos y WhatsApp, 5. Antes de abrir el PR, 6. Convenciones del código, 7. Límites, AGENTS.md · Reglas para agentes de IA (+1 more)

### Community 55 - "test_auth.py"
Cohesion: 0.14
Nodes (17): nextConfig, next, CarteraPage(), metadata, BuscarCliente(), Busqueda, Carga, ListaDeudas() (+9 more)

### Community 64 - "test_clientes_seccion.py"
Cohesion: 0.26
Nodes (16): _campos(), _deuda(), _otro_cliente(), _pedido(), test_clientes_e1_lista_todos_en_orden_alfabetico_con_saldo_de_deudas_abiertas(), test_clientes_e2_sin_clientes_la_lista_viene_vacia(), test_clientes_e3_ver_un_cliente_devuelve_sus_datos(), test_clientes_e4_conservar_el_mismo_telefono_no_es_conflicto() (+8 more)

### Community 65 - "test_hu08_despacho.py"
Cohesion: 0.20
Nodes (29): _bodega(), _caro(), _domicilio(), labial(), _pedido(), polvo(), test_hu08_e1_asignar_repartidor(), test_hu08_e1_credito_desde_100000_suma_el_envio_a_la_deuda() (+21 more)

### Community 66 - "test_initial_users.py"
Cohesion: 0.22
Nodes (8): 1. La rama `main` es producción, 2. Antes de escribir código, 3. Base de datos, 4. Secretos, datos y WhatsApp, 5. Antes de abrir el PR, 6. Convenciones del código, 7. Límites, Reglas para Windsurf

### Community 67 - "detalle-pedido.tsx"
Cohesion: 0.18
Nodes (15): Campos, Carga, Dato(), DatosEntrega(), Despacho(), DetallePedido(), Entregar(), Errores (+7 more)

### Community 68 - "servicios/auth.py"
Cohesion: 0.13
Nodes (21): DisponibilidadLinea, error_en_ajuste(), esta_agotado(), esta_disponible(), ItemInventario, unidades_faltantes(), verificar_inventario(), verificar_linea() (+13 more)

### Community 69 - "require_role"
Cohesion: 0.12
Nodes (14): require_role(), owner_only_route(), Arquitectura, Autenticación y permisos, Cartera: generación de la deuda (HU10), Decisiones pendientes, Demostración del sprint 1 (no es una HU), Despliegue en Vercel (+6 more)

### Community 70 - "buscar_cliente"
Cohesion: 0.25
Nodes (8): 1. La rama `main` es producción, 2. Antes de escribir código, 3. Base de datos, 4. Secretos, datos y WhatsApp, 5. Antes de abrir el PR, 6. Convenciones del código, 7. Límites, GEMINI.md · Reglas para Gemini

### Community 71 - "session-panel.tsx"
Cohesion: 0.11
Nodes (21): ChangePasswordPage(), metadata, LoginPage(), metadata, PanelLayout(), ChangePasswordForm(), Errors, LoginForm() (+13 more)

### Community 72 - "ErrorAlmacen"
Cohesion: 0.13
Nodes (4): ErrorAlmacen, AlmacenLocal, AlmacenSupabase, get_almacen_imagenes()

### Community 73 - "test_pedido.py"
Cohesion: 0.15
Nodes (17): agrupar_lineas(), calcular_total(), cuota_inicial_valida(), estado_inicial(), LineaPedido, requiere_cuota_inicial(), calcular_pedido(), test_hu01_e1_producto_repetido_suma_cantidades() (+9 more)

### Community 74 - "supabase@3.2.0"
Cohesion: 0.21
Nodes (15): admin(), _contar(), _estado_de_cuenta(), test_demo_borra_tambien_la_version_con_etiqueta(), test_demo_borrar_quita_solo_lo_de_demostracion(), test_demo_borrar_sin_datos_no_hace_nada(), test_demo_carga_clientes_pedidos_y_deudas(), test_demo_deja_cada_escenario_de_hu10_y_hu11() (+7 more)

### Community 75 - "test_hu02_verificar_inventario.py"
Cohesion: 0.21
Nodes (17): _linea(), _pedido(), test_hu02_consultar_inventario_requiere_sesion(), test_hu02_e1_e2_calculo_previo_muestra_existencias_sin_guardar(), test_hu02_e1_existencias_suficientes_marca_disponible_y_no_requiere_compra(), test_hu02_e1_lista_de_pedidos_muestra_que_no_requiere_compra(), test_hu02_e2_existencia_menor_muestra_existencia_y_faltantes_y_requiere_compra(), test_hu02_e2_filtro_de_pedidos_que_requieren_compra() (+9 more)

### Community 76 - "reglas/producto.py"
Cohesion: 0.18
Nodes (9): error_en_proveedores(), precio_compra_de_referencia(), vende_por_debajo_del_costo(), test_hu01_e5_aviso_cuando_se_vende_por_debajo_del_costo(), test_inventario_e3_al_menos_un_precio(), test_inventario_e3_aviso_de_venta_bajo_costo_usa_el_precio_mas_alto(), test_inventario_e3_precio_de_referencia_es_el_mas_alto_de_los_proveedores(), test_inventario_e3_proveedores_validos() (+1 more)

### Community 77 - "get_session"
Cohesion: 0.10
Nodes (12): get_session(), despachar(), detalle_pedido(), entregar(), guardar_entrega(), verificar_despacho(), calcular_pedido(), listar_pedidos() (+4 more)

### Community 78 - "nuevo-pedido.tsx"
Cohesion: 0.16
Nodes (10): InventarioPage(), metadata, estadoDe(), ListaInventario(), accion(), ajustado(), cambiarActivo(), reemplazar() (+2 more)

### Community 80 - "test_inventario_productos.py"
Cohesion: 0.09
Nodes (35): AlmacenEnMemoria, _campos(), test_hu01_busca_productos_por_nombre_o_marca(), test_hu01_e5_imagen_que_no_es_jpg_png_ni_webp_se_rechaza(), test_hu01_e5_precios_deben_ser_mayores_a_cero(), test_hu01_e5_producto_exige_precio_de_compra_y_de_venta(), test_hu01_e5_producto_sin_imagen_no_se_guarda(), test_hu01_e5_proveedor_es_opcional_pero_debe_existir() (+27 more)

### Community 81 - "schemas/productos.py"
Cohesion: 0.07
Nodes (18): EntregaNueva, CalculoPedido, _id_obligatorio(), LineaCalculada, LineaNueva, PedidoNuevo, PedidoParaCalcular, AjusteNuevo (+10 more)

### Community 82 - "test_initial_users.py"
Cohesion: 0.26
Nodes (10): _add_user(), _change(), _login(), test_setup_users_admin_passes_every_role_check(), test_setup_users_change_password_requires_a_session(), test_setup_users_changing_password_unlocks_the_system(), test_setup_users_invalid_new_password_returns_422_on_the_field(), test_setup_users_migration_creates_three_accounts_with_temporary_password() (+2 more)

### Community 83 - "servicios/pedidos.py"
Cohesion: 0.22
Nodes (9): PedidoEnLista, pedido_listo_para_despachar(), a_lista(), _cliente(), crear_pedido(), listar_pedidos(), obtener_pedido(), _productos_del_pedido() (+1 more)

### Community 84 - "Backlog por sprint"
Cohesion: 0.40
Nodes (5): Backlog por sprint, Fuera del backlog actual, Sprint 1 · 27 nov – 2 dic 2026, Sprint 2 · 3 – 9 dic 2026, Sprint 3 · 10 – 15 dic 2026

### Community 85 - "al_cambiar_estado"
Cohesion: 0.25
Nodes (7): al_cambiar_estado(), cargar_envio_a_deuda(), _cliente_y_deudas(), _deuda_del_pedido(), generar_deuda(), listar_deudas(), _unidades()

### Community 87 - "viewport"
Cohesion: 0.25
Nodes (3): deudas_de_cliente(), estado_de_cuenta(), listar_deudas()

### Community 88 - "test_inicio_por_rol.py"
Cohesion: 0.22
Nodes (10): Deuda, DetallePedido, _deuda(), _pedido(), test_inicio_cartera_del_contador(), test_inicio_cuenta_pendientes_de_la_duena(), test_inicio_mismos_datos_para_duena_y_contador(), test_inicio_no_cuenta_agotados_desactivados() (+2 more)

### Community 89 - "0004 · Ids enteros que suben de uno en uno"
Cohesion: 0.40
Nodes (5): 0004 · Ids enteros que suben de uno en uno, Alternativas consideradas, Consecuencias, Contexto, Decisión

### Community 90 - "servicios/demo.py"
Cohesion: 0.15
Nodes (9): borrar_demo(), cargar_demo(), ClienteCargado, _ClienteDemo, demo_cargada(), _imagen_png(), _ProductoDemo, ResultadoBorrado (+1 more)

### Community 92 - "_crear_pedido"
Cohesion: 0.20
Nodes (4): estado_pago_inicial(), _crear_pedido(), _PedidoDemo, test_hu01_e1_contado_queda_pendiente_de_pago_y_credito_sin_estado_de_pago()

### Community 94 - "AlmacenImagenes"
Cohesion: 0.47
Nodes (3): imagen_producto(), AlmacenImagenes, leer_imagen()

### Community 96 - "api/conftest.py"
Cohesion: 0.11
Nodes (7): almacen(), cliente(), contador(), duena(), productos(), client(), settings()

## Knowledge Gaps
- **3 isolated node(s):** `ADR-0003`, `ADR-0003`, `maga-makeup-api`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 698 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `6. Componentes` connect `Guía de diseño de la interfaz` to `servicios/inicio.py`?**
  _High betweenness centrality (0.305) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `error()` (e.g. with `login()` and `update_password()`) actually correct?**
  _`error()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0003`, `ADR-0003`, `maga-makeup-api` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `routers/clientes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05945945945945946 - nodes in this community are weakly interconnected._
- **Why does `Badges de estado del pedido` connect `servicios/inicio.py` to `Guía de diseño de la interfaz`?**
  _High betweenness centrality (0.303) - this node is a cross-community bridge._
- **Should `routers/auth.py` be split into smaller, more focused modules?**
  _Cohesion score 0.13968253968253969 - nodes in this community are weakly interconnected._
- **Why does `Badges de inventario` connect `Guía de diseño de la interfaz` to `lista-pedidos.tsx`?**
  _High betweenness centrality (0.263) - this node is a cross-community bridge._