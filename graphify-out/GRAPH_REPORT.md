# Graph Report - Maga_Makeup_Management_Software  (2026-12-15)

## Corpus Check
- 197 files · ~96,888 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 8 file(s) not represented in the graph (top: (none) 5, .mdc 1, .example 1)

## Summary
- 2078 nodes · 5487 edges · 100 communities (85 shown, 15 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 146 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `95355449`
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
- resumen
- al_cambiar_estado
- components.json
- servicios/cartera.py
- Contexto del proyecto Maga Make Up
- package.json
- lista-pedidos.tsx
- cuota_inicial.py
- dependencies
- engines
- test_hu11_estado_cuenta.py
- Cómo trabajamos
- Reglas de negocio
- db-reset.mjs
- eslint.config.mjs
- CLAUDE.md
- scripts
- estado-cuenta.tsx
- test_demo_sprint1.py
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
- servicios/inicio.py
- ErrorAlmacen
- test_pedido.py
- test_demo_sprint1.py
- test_hu02_verificar_inventario.py
- test_hu01_clientes.py
- current_user
- lista-inventario.tsx
- nuevo-pedido.tsx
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
- ChangePasswordRequest
- require_role
- Arquitectura
- servicios/compras.py
- ErrorCampo
- Modelo de datos (propuesta inicial)
- normalizar_telefono
- cn

## God Nodes (most connected - your core abstractions)
1. `cn()` - 70 edges
2. `get_session()` - 50 edges
3. `formatearPesos()` - 36 edges
4. `react` - 34 edges
5. `User` - 33 edges
6. `error()` - 33 edges
7. `lucide-react` - 31 edges
8. `Cliente` - 29 edges
9. `Pedido` - 28 edges
10. `Producto` - 28 edges

## Surprising Connections (you probably didn't know these)
- `Despliegue en Vercel` --references--> `main()`  [INFERRED]
  docs/arquitectura.md → backend/scripts/create_user.py
- `Cartera: generación de la deuda (HU10)` --references--> `current_user()`  [INFERRED]
  docs/arquitectura.md → backend/auth.py
- `Estados de la compra` --references--> `BadgeCompra()`  [INFERRED]
  docs/arquitectura.md → src/components/estado-pedido.tsx
- `Badges de inventario` --references--> `BadgeInventario()`  [INFERRED]
  docs/diseno.md → src/components/estado-pedido.tsx
- `Badges de compra` --references--> `BadgeCompra()`  [INFERRED]
  docs/diseno.md → src/components/estado-pedido.tsx

## Import Cycles
- None detected.

## Communities (100 total, 15 thin omitted)

### Community 0 - "buscar_cliente"
Cohesion: 0.09
Nodes (14): actualizar_cliente(), buscar_cliente(), buscar_clientes(), listar_clientes(), registrar_cliente(), ver_cliente(), ClienteEnLista, ClienteSalida (+6 more)

### Community 1 - "schemas/clientes.py"
Cohesion: 0.13
Nodes (17): session_user(), to_current_user(), _field_error(), login(), logout(), me(), _set_session_cookie(), update_password() (+9 more)

### Community 2 - "schemas/pedidos.py"
Cohesion: 0.21
Nodes (9): CalculoPedido, CuotaInicialNueva, LineaCalculada, LineaNueva, PagoCuotaNuevo, PagoCuotaSalida, PedidoEnLista, PedidoParaCalcular (+1 more)

### Community 3 - "main.py"
Cohesion: 0.20
Nodes (28): _campos(), _compra(), _existencia(), _llegada(), _proveedor_id(), test_hu07_compra_con_proveedor_o_producto_que_no_existe(), test_hu07_compra_no_repite_productos(), test_hu07_compra_que_no_existe() (+20 more)

### Community 4 - "cn"
Cohesion: 0.09
Nodes (34): lucide-react, react, Errores, MENSAJES, CampoCantidad(), Encabezado(), Errores, LineaLlegada (+26 more)

### Community 5 - "api.ts"
Cohesion: 0.06
Nodes (40): TEXTOS, TONOS, Errores, Fila, elegir(), Errores, leerComoDataUrl(), MENSAJES (+32 more)

### Community 6 - "test_hu04_cuota_inicial.py"
Cohesion: 0.22
Nodes (25): _cuantos(), _error(), _hoy(), _pago(), _pedido(), test_hu04_e1_cuota_en_rango_al_registrar_queda_esperando_cuota(), test_hu04_e1_cuota_pagada_ya_no_se_cambia(), test_hu04_e1_cuota_se_puede_corregir_mientras_no_se_pague() (+17 more)

### Community 7 - "inicio-por-rol.tsx"
Cohesion: 0.10
Nodes (30): HomePage(), ApiStatus(), State, Accion, Carga, DemoSprint1(), cargar(), QUE_MUESTRA (+22 more)

### Community 8 - "Guía de diseño de la interfaz"
Cohesion: 0.07
Nodes (29): 10. Accesibilidad, 11. Movimiento, 12. Marca, 13. Lista de revisión antes de pedir review, 1. Principios, 2. Colores, 3. Tipografía, 4. Espaciado, radios y sombras (+21 more)

### Community 9 - "steps"
Cohesion: 0.10
Nodes (23): runs-on, steps, concurrency, cancel-in-progress, group, runs-on, steps, jobs (+15 more)

### Community 10 - "test_hu01_pedidos.py"
Cohesion: 0.27
Nodes (18): _campos(), _cuantos(), _pedido(), test_hu01_contado_desde_100000_si_se_guarda(), test_hu01_e1_consecutivos_crecen_de_uno_en_uno(), test_hu01_e1_credito_menor_a_100000_queda_registrado(), test_hu01_e1_domicilio_sin_direccion_usa_la_de_trabajo(), test_hu01_e1_pedido_de_contado_queda_registrado_con_consecutivo() (+10 more)

### Community 11 - "get_session"
Cohesion: 0.08
Nodes (24): get_session(), AjusteInventario, activar_producto(), ajustar_existencia(), buscar_productos(), desactivar_producto(), editar_producto(), historial_de_ajustes() (+16 more)

### Community 12 - "estado_cuenta_pdf.py"
Cohesion: 0.13
Nodes (23): _alto_texto(), _compra(), _dato(), _Documento, _en_colombia(), _encabezado(), _fila_valor(), formatear_fecha() (+15 more)

### Community 13 - "imagenes.py"
Cohesion: 0.29
Nodes (14): _login(), test_setup_login_document_with_letters_returns_422_with_message(), test_setup_login_empty_password_returns_422_with_message(), test_setup_login_five_failed_attempts_lock_for_15_minutes(), test_setup_login_inactive_user_cannot_log_in(), test_setup_login_logout_clears_the_cookie(), test_setup_login_me_returns_the_logged_in_user(), test_setup_login_me_without_cookie_returns_401() (+6 more)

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
Cohesion: 0.11
Nodes (23): AbonoSalida, CompraEstadoCuenta, DeudaEnLista, DeudaSalida, DeudasCliente, ClienteResumen, LineaSalida, a_lista() (+15 more)

### Community 18 - "resumen"
Cohesion: 0.17
Nodes (7): inicio(), ClienteConSaldo, DeudaAntigua, Inicio, ProductoAgotado, _cliente(), resumen()

### Community 19 - "al_cambiar_estado"
Cohesion: 0.10
Nodes (23): genera_deuda(), momento_de_deuda(), saldo_cliente(), saldo_inicial(), situacion_estado_cuenta(), valor_compra(), envio_a_cargo_del_cliente(), envio_cargado_al_cliente() (+15 more)

### Community 20 - "components.json"
Cohesion: 0.11
Nodes (17): aliases, components, hooks, lib, ui, utils, iconLibrary, rsc (+9 more)

### Community 21 - "servicios/cartera.py"
Cohesion: 0.11
Nodes (12): Base, Cliente, Compra, Deuda, Pago, Pedido, Producto, Proveedor (+4 more)

### Community 22 - "Contexto del proyecto Maga Make Up"
Cohesion: 0.12
Nodes (17): 10. El equipo, 11. Fuentes y vigencia, 1. El negocio, 2. El problema, 3. La solución (modelo verbal de la solución), 4. Actores y roles, 5. Ciclo de vida de un pedido, 6. Reglas de negocio (+9 more)

### Community 23 - "package.json"
Cohesion: 0.14
Nodes (19): devDependencies, concurrently@10.0.7, tailwindcss@4.3.3, @tailwindcss/turbopack@4.3.3, @types/node@^20, @types/react@^19, @types/react-dom@^19, typescript@^5 (+11 more)

### Community 24 - "lista-pedidos.tsx"
Cohesion: 0.08
Nodes (34): ClientesPage(), metadata, metadata, PedidosPage(), Chip(), Carga, coincide(), Filtro (+26 more)

### Community 25 - "cuota_inicial.py"
Cohesion: 0.25
Nodes (19): _cambiar(), _cuantas(), _pedido(), test_hu10_cliente_inexistente_responde_404(), test_hu10_deudas_exigen_sesion(), test_hu10_e1_credito_menor_100000_genera_deuda_al_entregar(), test_hu10_e1_credito_menor_100000_no_genera_deuda_antes_de_entregar(), test_hu10_e2_credito_desde_100000_genera_deuda_al_pagar_cuota() (+11 more)

### Community 26 - "dependencies"
Cohesion: 0.14
Nodes (14): dependencies, class-variance-authority@0.7.1, clsx@2.1.1, lucide-react@^1.73.0, next@16.4.6, react@19.3.0, react-dom@19.3.0, tailwind-merge@3.7.1 (+6 more)

### Community 29 - "test_hu11_estado_cuenta.py"
Cohesion: 0.18
Nodes (23): _con_deuda(), _deudas_de_laura(), _otro_cliente(), _pedido(), test_hu11_buscar_cliente_incluye_clientes_sin_deudas(), test_hu11_buscar_cliente_no_interpreta_comodines(), test_hu11_buscar_cliente_pide_al_menos_2_caracteres(), test_hu11_buscar_cliente_por_comienzo_del_telefono() (+15 more)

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

### Community 37 - "test_demo_sprint1.py"
Cohesion: 0.12
Nodes (12): get_engine(), normalize_url(), main(), is_valid_document(), normalize_document(), hash_password(), verify_password(), test_setup_users_migration_creates_three_accounts_with_temporary_password() (+4 more)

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
Nodes (25): ChangePasswordPage(), metadata, LoginPage(), metadata, PanelLayout(), ChangePasswordForm(), Errors, MESSAGES (+17 more)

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
Cohesion: 0.11
Nodes (23): nextConfig, next, CarteraPage(), metadata, BuscarCliente(), Busqueda, Carga, ListaDeudas() (+15 more)

### Community 64 - "test_clientes_seccion.py"
Cohesion: 0.26
Nodes (16): _campos(), _deuda(), _otro_cliente(), _pedido(), test_clientes_e1_lista_todos_en_orden_alfabetico_con_saldo_de_deudas_abiertas(), test_clientes_e2_sin_clientes_la_lista_viene_vacia(), test_clientes_e3_ver_un_cliente_devuelve_sus_datos(), test_clientes_e4_conservar_el_mismo_telefono_no_es_conflicto() (+8 more)

### Community 65 - "cargar_demo"
Cohesion: 0.11
Nodes (7): borrar_demo(), cargar_demo(), estado_demo(), _resumen(), DemoBorrada, DemoCargada, EstadoDemo

### Community 66 - "Reglas para Windsurf"
Cohesion: 0.22
Nodes (8): 1. La rama `main` es producción, 2. Antes de escribir código, 3. Base de datos, 4. Secretos, datos y WhatsApp, 5. Antes de abrir el PR, 6. Convenciones del código, 7. Límites, Reglas para Windsurf

### Community 67 - "nuevo-pedido.tsx"
Cohesion: 0.10
Nodes (24): error_en_linea_de_llegada(), estado_tras_llegada(), LineaLlegada, llegada_vacia(), primer_repetido(), total_compra(), unidades_faltantes(), unidades_que_suben() (+16 more)

### Community 68 - "test_inventario.py"
Cohesion: 0.07
Nodes (33): DisponibilidadLinea, error_en_ajuste(), esta_agotado(), esta_disponible(), ItemInventario, unidades_faltantes(), verificar_inventario(), verificar_linea() (+25 more)

### Community 69 - "api/conftest.py"
Cohesion: 0.10
Nodes (9): get_settings(), Settings, ProductoProveedor, get_almacen_imagenes(), almacen(), cliente(), contador(), duena() (+1 more)

### Community 70 - "GEMINI.md · Reglas para Gemini"
Cohesion: 0.25
Nodes (8): 1. La rama `main` es producción, 2. Antes de escribir código, 3. Base de datos, 4. Secretos, datos y WhatsApp, 5. Antes de abrir el PR, 6. Convenciones del código, 7. Límites, GEMINI.md · Reglas para Gemini

### Community 71 - "servicios/inicio.py"
Cohesion: 0.14
Nodes (12): compra_por_recibir(), contado_sin_pagar(), deuda_antigua(), dias_desde(), necesita_compra(), pedido_en_curso(), test_inicio_contador_ve_deudas_de_mas_de_30_dias(), test_inicio_dias_desde_acepta_fechas_sin_zona_y_no_da_negativos() (+4 more)

### Community 72 - "ErrorAlmacen"
Cohesion: 0.21
Nodes (3): ErrorAlmacen, AlmacenLocal, AlmacenSupabase

### Community 73 - "test_pedido.py"
Cohesion: 0.15
Nodes (14): agrupar_lineas(), cuota_inicial_valida(), estado_inicial(), estado_pago_inicial(), puede_fijar_cuota(), requiere_cuota_inicial(), test_hu01_e1_contado_queda_pendiente_de_pago_y_credito_sin_estado_de_pago(), test_hu01_e1_producto_repetido_suma_cantidades() (+6 more)

### Community 74 - "test_demo_sprint1.py"
Cohesion: 0.21
Nodes (15): admin(), _contar(), _estado_de_cuenta(), test_demo_borra_tambien_la_version_con_etiqueta(), test_demo_borrar_quita_solo_lo_de_demostracion(), test_demo_borrar_sin_datos_no_hace_nada(), test_demo_carga_clientes_pedidos_y_deudas(), test_demo_deja_cada_escenario_de_hu10_y_hu11() (+7 more)

### Community 75 - "test_hu02_verificar_inventario.py"
Cohesion: 0.21
Nodes (17): _linea(), _pedido(), test_hu02_consultar_inventario_requiere_sesion(), test_hu02_e1_e2_calculo_previo_muestra_existencias_sin_guardar(), test_hu02_e1_existencias_suficientes_marca_disponible_y_no_requiere_compra(), test_hu02_e1_lista_de_pedidos_muestra_que_no_requiere_compra(), test_hu02_e2_existencia_menor_muestra_existencia_y_faltantes_y_requiere_compra(), test_hu02_e2_filtro_de_pedidos_que_requieren_compra() (+9 more)

### Community 76 - "test_hu01_clientes.py"
Cohesion: 0.12
Nodes (21): ComprasPage(), metadata, Abierta, Carga, Filtro, FILTROS, ListaCompras(), llegada() (+13 more)

### Community 77 - "current_user"
Cohesion: 0.16
Nodes (6): current_user(), calcular_pedido(), fijar_cuota_inicial(), listar_pedidos(), registrar_pago_cuota_inicial(), registrar_pedido()

### Community 78 - "lista-inventario.tsx"
Cohesion: 0.23
Nodes (8): InventarioPage(), metadata, estadoDe(), ListaInventario(), accion(), ajustado(), cambiarActivo(), reemplazar()

### Community 79 - "nuevo-pedido.tsx"
Cohesion: 0.09
Nodes (20): BadgeInventario(), COMPRAS, ESTADOS, INVENTARIO, Inventario, Tono, TONOS, Busqueda (+12 more)

### Community 80 - "test_inventario_productos.py"
Cohesion: 0.09
Nodes (35): AlmacenEnMemoria, _campos(), test_hu01_busca_productos_por_nombre_o_marca(), test_hu01_e5_imagen_que_no_es_jpg_png_ni_webp_se_rechaza(), test_hu01_e5_precios_deben_ser_mayores_a_cero(), test_hu01_e5_producto_exige_precio_de_compra_y_de_venta(), test_hu01_e5_producto_sin_imagen_no_se_guarda(), test_hu01_e5_proveedor_es_opcional_pero_debe_existir() (+27 more)

### Community 81 - "error"
Cohesion: 0.05
Nodes (21): ClienteNuevo, validar_telefono(), _cantidad_no_negativa(), _id(), LineaCompraNueva, LineaLlegadaNueva, _lista(), _cuota_inicial() (+13 more)

### Community 82 - "test_initial_users.py"
Cohesion: 0.31
Nodes (9): _add_user(), _change(), _login(), test_setup_users_admin_passes_every_role_check(), test_setup_users_change_password_requires_a_session(), test_setup_users_changing_password_unlocks_the_system(), test_setup_users_invalid_new_password_returns_422_on_the_field(), test_setup_users_temporary_password_only_allows_me_and_change() (+1 more)

### Community 83 - "servicios/pedidos.py"
Cohesion: 0.19
Nodes (14): calcular_total(), LineaPedido, a_lista(), a_salida(), calcular_pedido(), _cliente(), crear_pedido(), listar_pedidos() (+6 more)

### Community 84 - "Backlog por sprint"
Cohesion: 0.40
Nodes (5): Backlog por sprint, Fuera del backlog actual, Sprint 1 · 27 nov – 2 dic 2026, Sprint 2 · 3 – 9 dic 2026, Sprint 3 · 10 – 15 dic 2026

### Community 85 - "reglas/pago.py"
Cohesion: 0.16
Nodes (8): fecha_pago_valida(), medio_valido(), pago_cuota_completo(), requiere_comprobante(), test_hu04_e3_fecha_del_pago_no_es_futura(), test_hu04_e4_cuota_se_paga_por_su_valor_exacto(), test_hu04_e5_transferencia_requiere_comprobante(), test_rn04_medios_de_pago()

### Community 87 - "routers/cartera.py"
Cohesion: 0.15
Nodes (7): deudas_de_cliente(), estado_de_cuenta(), estado_de_cuenta_pdf(), listar_deudas(), EstadoCuenta, generar_pdf(), nombre_archivo()

### Community 88 - "DetallePedido"
Cohesion: 0.26
Nodes (9): DetallePedido, _deuda(), _pedido(), test_inicio_cartera_del_contador(), test_inicio_cuenta_pendientes_de_la_duena(), test_inicio_mismos_datos_para_duena_y_contador(), test_inicio_no_cuenta_agotados_desactivados(), test_inicio_requiere_sesion() (+1 more)

### Community 89 - "0004 · Ids enteros que suben de uno en uno"
Cohesion: 0.40
Nodes (5): 0004 · Ids enteros que suben de uno en uno, Alternativas consideradas, Consecuencias, Contexto, Decisión

### Community 90 - "servicios/demo.py"
Cohesion: 0.07
Nodes (20): tipo_real_de_imagen(), borrar_demo(), cargar_demo(), ClienteCargado, _ClienteDemo, _crear_pedido(), demo_cargada(), _imagen_png() (+12 more)

### Community 91 - "cuota_inicial.py"
Cohesion: 0.22
Nodes (6): PagoSalida, _fecha_del_pago(), fijar_cuota_inicial(), _pedido(), _pesos(), registrar_pago_cuota()

### Community 93 - "require_role"
Cohesion: 0.29
Nodes (3): require_role(), owner_only_route(), Demostración del sprint 1 (no es una HU)

### Community 94 - "Arquitectura"
Cohesion: 0.25
Nodes (8): Arquitectura, Autenticación y permisos, Decisiones pendientes, Despliegue en Vercel, Enrutamiento, Entornos y variables, Estructura de carpetas, Vista general

### Community 95 - "servicios/compras.py"
Cohesion: 0.10
Nodes (16): DetalleCompra, listar_compras(), registrar_compra(), registrar_llegada(), ver_compra(), CompraNueva, CompraSalida, LineaCompraSalida (+8 more)

### Community 97 - "ErrorCampo"
Cohesion: 0.11
Nodes (5): registrar_manejadores(), Health, health(), ErrorCampo, NoEncontrado

### Community 100 - "Modelo de datos (propuesta inicial)"
Cohesion: 0.21
Nodes (12): cuota_inicial_por_fijar(), esperando_cuota_inicial(), test_inicio_duena_ve_pedidos_con_cuota_inicial_por_fijar(), test_inicio_duena_ve_pedidos_esperando_cuota_inicial(), Cartera: generación de la deuda (HU10), Cuota inicial (HU04), Estados de la compra, Estados del pedido (+4 more)

### Community 102 - "normalizar_telefono"
Cohesion: 0.33
Nodes (3): normalizar_telefono(), telefono_valido(), test_hu01_e4_telefono_se_normaliza_y_valida()

### Community 105 - "cn"
Cohesion: 0.08
Nodes (41): FormularioCliente(), cambiar(), texto(), precioSugerido(), RegistrarCompra(), agregarProducto(), cerrar(), guardar() (+33 more)

## Knowledge Gaps
- **3 isolated node(s):** `ADR-0003`, `maga-makeup-api`, `ADR-0003`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 764 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **15 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Estados del pedido` connect `Modelo de datos (propuesta inicial)` to `Arquitectura`?**
  _High betweenness centrality (0.324) - this node is a cross-community bridge._
- **What connects `ADR-0003`, `maga-makeup-api`, `ADR-0003` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `buscar_cliente` be split into smaller, more focused modules?**
  _Cohesion score 0.09103840682788052 - nodes in this community are weakly interconnected._
- **Why does `BadgeCompra()` connect `test_hu01_clientes.py` to `Modelo de datos (propuesta inicial)`, `cn`, `Guía de diseño de la interfaz`, `cn`, `nuevo-pedido.tsx`?**
  _High betweenness centrality (0.321) - this node is a cross-community bridge._
- **Should `schemas/clientes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12941176470588237 - nodes in this community are weakly interconnected._
- **Why does `Estados de la compra` connect `Modelo de datos (propuesta inicial)` to `test_hu01_clientes.py`?**
  _High betweenness centrality (0.320) - this node is a cross-community bridge._
- **Should `cn` be split into smaller, more focused modules?**
  _Cohesion score 0.09438775510204081 - nodes in this community are weakly interconnected._