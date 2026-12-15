# Graph Report - maga_makeup_management_software  (2026-12-14)

## Corpus Check
- 194 files · ~95,115 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 8 file(s) not represented in the graph (top: (none) 5, .mdc 1, .example 1)

## Summary
- 2027 nodes · 5311 edges · 100 communities (84 shown, 16 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 196 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `59f66f5e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- routers/clientes.py
- test_autorizacion.py
- backend/auth.py
- servicios/despacho.py
- api.ts
- nuevo-pedido.tsx
- test_inicio.py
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
- servicios/cartera.py
- ChangePasswordRequest
- current_user
- components.json
- modelos/__init__.py
- Contexto del proyecto Maga Make Up
- devDependencies
- lista-pedidos.tsx
- test_hu10_deudas.py
- dependencies
- package.json
- 6. Componentes
- Cómo trabajamos
- Reglas de negocio
- migrate.mjs
- UUID
- CLAUDE.md
- scripts
- cuota_inicial_por_fijar
- User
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
- test_compras.py
- servicios/auth.py
- require_role
- buscar_cliente
- servicios/inicio.py
- ErrorAlmacen
- test_pedido.py
- supabase@3.2.0
- test_hu02_verificar_inventario.py
- reglas/producto.py
- health.py
- nuevo-pedido.tsx
- require_role
- test_inventario_productos.py
- schemas/productos.py
- test_initial_users.py
- servicios/pedidos.py
- Backlog por sprint
- al_cambiar_estado
- proxy.ts
- routers/cartera.py
- test_inicio_por_rol.py
- 0004 · Ids enteros que suben de uno en uno
- servicios/productos.py
- buscar_productos
- contado_sin_pagar
- 5. Estructura de las pantallas
- Modelo de datos (propuesta inicial)
- api/conftest.py
- test_hu05_autorizacion.py
- test_hu01_clientes.py
- normalizar_telefono
- servicios/demo.py

## God Nodes (most connected - your core abstractions)
1. `cn()` - 65 edges
2. `get_session()` - 48 edges
3. `react` - 33 edges
4. `User` - 31 edges
5. `error()` - 30 edges
6. `formatearPesos()` - 30 edges
7. `lucide-react` - 30 edges
8. `Producto` - 26 edges
9. `current_user()` - 26 edges
10. `Cliente` - 25 edges

## Surprising Connections (you probably didn't know these)
- `Sprint 1 · 27 nov – 2 dic 2026` --references--> `al_cambiar_estado()`  [INFERRED]
  docs/backlog.md → backend/servicios/cartera.py
- `Decisión` --references--> `Id`  [INFERRED]
  docs/decisiones/0004-ids-enteros.md → src/lib/api.ts
- `Despliegue en Vercel` --references--> `main()`  [INFERRED]
  docs/arquitectura.md → backend/scripts/create_user.py
- `Cartera: generación de la deuda (HU10)` --references--> `current_user()`  [INFERRED]
  docs/arquitectura.md → backend/auth.py
- `Estados de la compra` --references--> `BadgeCompra()`  [INFERRED]
  docs/arquitectura.md → src/components/estado-pedido.tsx

## Import Cycles
- None detected.

## Communities (100 total, 16 thin omitted)

### Community 0 - "routers/clientes.py"
Cohesion: 0.09
Nodes (15): actualizar_cliente(), buscar_clientes(), listar_clientes(), registrar_cliente(), ver_cliente(), ClienteEnLista, ClienteNuevo, ClienteSalida (+7 more)

### Community 1 - "test_autorizacion.py"
Cohesion: 0.13
Nodes (20): agrupar_por_proveedor(), aviso_autorizacion(), aviso_sin_proveedor(), Faltante, LineaCompra, PrecioProveedor, proveedor_mas_barato(), puede_autorizar() (+12 more)

### Community 2 - "backend/auth.py"
Cohesion: 0.18
Nodes (7): current_user(), logged_in_user(), session_user(), to_current_user(), me(), CurrentUser, InvalidToken

### Community 3 - "servicios/despacho.py"
Cohesion: 0.20
Nodes (28): _campos(), _compra(), _existencia(), _llegada(), _proveedor_id(), test_hu07_compra_con_proveedor_o_producto_que_no_existe(), test_hu07_compra_no_repite_productos(), test_hu07_compra_que_no_existe() (+20 more)

### Community 4 - "api.ts"
Cohesion: 0.08
Nodes (53): lucide-react, react, Errores, MENSAJES, CampoCantidad(), Errores, LineaLlegada, MENSAJES (+45 more)

### Community 5 - "nuevo-pedido.tsx"
Cohesion: 0.05
Nodes (38): State, TEXTOS, TONOS, COMPRAS, ESTADOS, INVENTARIO, Inventario, Tono (+30 more)

### Community 6 - "test_inicio.py"
Cohesion: 0.20
Nodes (8): compra_por_recibir(), deuda_antigua(), dias_desde(), necesita_compra(), test_inicio_contador_ve_deudas_de_mas_de_30_dias(), test_inicio_dias_desde_acepta_fechas_sin_zona_y_no_da_negativos(), test_inicio_duena_ve_compras_por_recibir(), test_inicio_duena_ve_pedidos_con_faltantes_en_curso()

### Community 7 - "lista-pedidos.tsx"
Cohesion: 0.10
Nodes (31): PanelLayout(), HomePage(), ApiStatus(), Accion, Carga, DemoSprint1(), cargar(), QUE_MUESTRA (+23 more)

### Community 8 - "Guía de diseño de la interfaz"
Cohesion: 0.14
Nodes (14): 10. Accesibilidad, 11. Movimiento, 12. Marca, 13. Lista de revisión antes de pedir review, 1. Principios, 2. Colores, 3. Tipografía, 4. Espaciado, radios y sombras (+6 more)

### Community 9 - "steps"
Cohesion: 0.10
Nodes (23): runs-on, steps, concurrency, cancel-in-progress, group, runs-on, steps, jobs (+15 more)

### Community 10 - "test_hu01_pedidos.py"
Cohesion: 0.25
Nodes (19): _campos(), _con_existencias(), _cuantos(), _pedido(), test_hu01_contado_desde_100000_si_se_guarda(), test_hu01_e1_consecutivos_crecen_de_uno_en_uno(), test_hu01_e1_credito_menor_a_100000_queda_registrado(), test_hu01_e1_domicilio_sin_direccion_usa_la_de_trabajo() (+11 more)

### Community 11 - "servicios/cartera.py"
Cohesion: 0.12
Nodes (18): get_session(), activar_producto(), ajustar_existencia(), buscar_productos(), desactivar_producto(), editar_producto(), historial_de_ajustes(), imagen_producto() (+10 more)

### Community 12 - "deudas_de_cliente"
Cohesion: 0.08
Nodes (47): _alto_texto(), _compra(), _dato(), _Documento, _en_colombia(), _encabezado(), _fila_valor(), formatear_fecha() (+39 more)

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

### Community 17 - "servicios/cartera.py"
Cohesion: 0.11
Nodes (18): CompraEstadoCuenta, DeudaSalida, LineaSalida, a_lista(), a_salida(), cargar_envio_a_deuda(), _cliente(), _cliente_y_deudas() (+10 more)

### Community 19 - "current_user"
Cohesion: 0.11
Nodes (17): saldo_cliente(), saldo_inicial(), situacion_estado_cuenta(), valor_compra(), envio_a_cargo_del_cliente(), envio_cargado_al_cliente(), test_hu10_e2_cuota_igual_al_total_deja_saldo_cero(), test_hu10_e2_saldo_es_total_menos_cuota() (+9 more)

### Community 20 - "components.json"
Cohesion: 0.11
Nodes (17): aliases, components, hooks, lib, ui, utils, iconLibrary, rsc (+9 more)

### Community 21 - "modelos/__init__.py"
Cohesion: 0.14
Nodes (14): Base, Cliente, Compra, DetalleCompra, Deuda, DetallePedido, Pedido, AjusteInventario (+6 more)

### Community 22 - "Contexto del proyecto Maga Make Up"
Cohesion: 0.12
Nodes (17): 10. El equipo, 11. Fuentes y vigencia, 1. El negocio, 2. El problema, 3. La solución (modelo verbal de la solución), 4. Actores y roles, 5. Ciclo de vida de un pedido, 6. Reglas de negocio (+9 more)

### Community 23 - "devDependencies"
Cohesion: 0.14
Nodes (19): devDependencies, concurrently@10.0.7, tailwindcss@4.3.3, @tailwindcss/turbopack@4.3.3, @types/node@^20, @types/react@^19, @types/react-dom@^19, typescript@^5 (+11 more)

### Community 24 - "lista-pedidos.tsx"
Cohesion: 0.05
Nodes (56): ClientesPage(), metadata, metadata, PedidosPage(), Chip(), FormularioCliente(), cambiar(), texto() (+48 more)

### Community 25 - "test_hu10_deudas.py"
Cohesion: 0.25
Nodes (19): _cambiar(), _cuantas(), _pedido(), test_hu10_cliente_inexistente_responde_404(), test_hu10_deudas_exigen_sesion(), test_hu10_e1_credito_menor_100000_genera_deuda_al_entregar(), test_hu10_e1_credito_menor_100000_no_genera_deuda_antes_de_entregar(), test_hu10_e2_credito_desde_100000_genera_deuda_al_pagar_cuota() (+11 more)

### Community 26 - "dependencies"
Cohesion: 0.14
Nodes (14): dependencies, class-variance-authority@0.7.1, clsx@2.1.1, lucide-react@^1.73.0, next@16.4.6, react@19.3.0, react-dom@19.3.0, tailwind-merge@3.7.1 (+6 more)

### Community 29 - "6. Componentes"
Cohesion: 0.18
Nodes (11): 6. Componentes, Avisos y confirmaciones, Badges de compra, Badges de inventario, Botones, Formularios, Recorrido del pedido, Sección Compras (HU07) (+3 more)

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

### Community 36 - "cuota_inicial_por_fijar"
Cohesion: 0.25
Nodes (7): cuota_inicial_por_fijar(), esperando_cuota_inicial(), test_inicio_duena_ve_pedidos_con_cuota_inicial_por_fijar(), test_inicio_duena_ve_pedidos_esperando_cuota_inicial(), Estados de la compra, Estados del pedido, Badges de estado del pedido

### Community 37 - "User"
Cohesion: 0.08
Nodes (17): get_engine(), normalize_url(), User, main(), is_valid_document(), normalize_document(), hash_password(), needs_rehash() (+9 more)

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
Cohesion: 0.10
Nodes (24): nextConfig, next, ChangePasswordPage(), metadata, LoginPage(), metadata, ChangePasswordForm(), Errors (+16 more)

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
Cohesion: 0.27
Nodes (6): create_token(), password_fingerprint(), read_token(), _secret(), test_setup_ids_old_session_with_uuid_user_id_is_rejected(), test_setup_ids_session_token_carries_the_integer_user_id()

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
Cohesion: 0.09
Nodes (36): EstadoCuentaPage(), instant, metadata, CarteraPage(), metadata, BuscarCliente(), Busqueda, Aviso() (+28 more)

### Community 64 - "test_clientes_seccion.py"
Cohesion: 0.26
Nodes (16): _campos(), _deuda(), _otro_cliente(), _pedido(), test_clientes_e1_lista_todos_en_orden_alfabetico_con_saldo_de_deudas_abiertas(), test_clientes_e2_sin_clientes_la_lista_viene_vacia(), test_clientes_e3_ver_un_cliente_devuelve_sus_datos(), test_clientes_e4_conservar_el_mismo_telefono_no_es_conflicto() (+8 more)

### Community 65 - "test_hu08_despacho.py"
Cohesion: 0.09
Nodes (5): borrar_demo(), cargar_demo(), estado_demo(), _resumen(), registrar_manejadores()

### Community 66 - "test_initial_users.py"
Cohesion: 0.22
Nodes (8): 1. La rama `main` es producción, 2. Antes de escribir código, 3. Base de datos, 4. Secretos, datos y WhatsApp, 5. Antes de abrir el PR, 6. Convenciones del código, 7. Límites, Reglas para Windsurf

### Community 67 - "test_compras.py"
Cohesion: 0.06
Nodes (34): error_en_linea_de_llegada(), estado_tras_llegada(), LineaLlegada, llegada_vacia(), primer_repetido(), total_compra(), unidades_faltantes(), unidades_que_suben() (+26 more)

### Community 68 - "servicios/auth.py"
Cohesion: 0.13
Nodes (22): DisponibilidadLinea, error_en_ajuste(), esta_agotado(), esta_disponible(), ItemInventario, unidades_faltantes(), verificar_inventario(), verificar_linea() (+14 more)

### Community 69 - "require_role"
Cohesion: 0.18
Nodes (6): CalculoPedido, _id_obligatorio(), LineaCalculada, LineaNueva, PedidoNuevo, PedidoParaCalcular

### Community 70 - "buscar_cliente"
Cohesion: 0.25
Nodes (8): 1. La rama `main` es producción, 2. Antes de escribir código, 3. Base de datos, 4. Secretos, datos y WhatsApp, 5. Antes de abrir el PR, 6. Convenciones del código, 7. Límites, GEMINI.md · Reglas para Gemini

### Community 71 - "servicios/inicio.py"
Cohesion: 0.15
Nodes (7): inicio(), ClienteConSaldo, DeudaAntigua, Inicio, ProductoAgotado, _cliente(), resumen()

### Community 72 - "ErrorAlmacen"
Cohesion: 0.21
Nodes (3): ErrorAlmacen, AlmacenLocal, AlmacenSupabase

### Community 73 - "test_pedido.py"
Cohesion: 0.10
Nodes (22): agrupar_lineas(), calcular_total(), cuota_inicial_valida(), estado_inicial(), estado_pago_inicial(), LineaPedido, requiere_cuota_inicial(), _crear_pedido() (+14 more)

### Community 74 - "supabase@3.2.0"
Cohesion: 0.21
Nodes (15): admin(), _contar(), _estado_de_cuenta(), test_demo_borra_tambien_la_version_con_etiqueta(), test_demo_borrar_quita_solo_lo_de_demostracion(), test_demo_borrar_sin_datos_no_hace_nada(), test_demo_carga_clientes_pedidos_y_deudas(), test_demo_deja_cada_escenario_de_hu10_y_hu11() (+7 more)

### Community 75 - "test_hu02_verificar_inventario.py"
Cohesion: 0.21
Nodes (17): _linea(), _pedido(), test_hu02_consultar_inventario_requiere_sesion(), test_hu02_e1_e2_calculo_previo_muestra_existencias_sin_guardar(), test_hu02_e1_existencias_suficientes_marca_disponible_y_no_requiere_compra(), test_hu02_e1_lista_de_pedidos_muestra_que_no_requiere_compra(), test_hu02_e2_existencia_menor_muestra_existencia_y_faltantes_y_requiere_compra(), test_hu02_e2_filtro_de_pedidos_que_requieren_compra() (+9 more)

### Community 76 - "reglas/producto.py"
Cohesion: 0.09
Nodes (29): ComprasPage(), metadata, Abierta, Carga, Filtro, FILTROS, ListaCompras(), llegada() (+21 more)

### Community 78 - "nuevo-pedido.tsx"
Cohesion: 0.16
Nodes (10): InventarioPage(), metadata, estadoDe(), ListaInventario(), accion(), ajustado(), cambiarActivo(), reemplazar() (+2 more)

### Community 79 - "require_role"
Cohesion: 0.16
Nodes (12): _field_error(), login(), logout(), _set_session_cookie(), update_password(), _as_utc(), authenticate(), change_password() (+4 more)

### Community 80 - "test_inventario_productos.py"
Cohesion: 0.08
Nodes (35): AlmacenEnMemoria, _campos(), test_hu01_busca_productos_por_nombre_o_marca(), test_hu01_e5_imagen_que_no_es_jpg_png_ni_webp_se_rechaza(), test_hu01_e5_precios_deben_ser_mayores_a_cero(), test_hu01_e5_producto_exige_precio_de_compra_y_de_venta(), test_hu01_e5_producto_sin_imagen_no_se_guarda(), test_hu01_e5_proveedor_es_opcional_pero_debe_existir() (+27 more)

### Community 81 - "schemas/productos.py"
Cohesion: 0.12
Nodes (9): _DatosProducto, _leer_imagen(), _precio_compra(), PrecioProveedor, ProductoNuevo, entero_obligatorio(), error(), texto_obligatorio() (+1 more)

### Community 82 - "test_initial_users.py"
Cohesion: 0.43
Nodes (9): _add_user(), _change(), _login(), test_setup_users_admin_passes_every_role_check(), test_setup_users_change_password_requires_a_session(), test_setup_users_changing_password_unlocks_the_system(), test_setup_users_invalid_new_password_returns_422_on_the_field(), test_setup_users_temporary_password_only_allows_me_and_change() (+1 more)

### Community 83 - "servicios/pedidos.py"
Cohesion: 0.14
Nodes (12): calcular_pedido(), listar_pedidos(), registrar_pedido(), PedidoEnLista, PedidoSalida, a_lista(), a_salida(), _aviso_compra() (+4 more)

### Community 84 - "Backlog por sprint"
Cohesion: 0.40
Nodes (5): Backlog por sprint, Fuera del backlog actual, Sprint 1 · 27 nov – 2 dic 2026, Sprint 2 · 3 – 9 dic 2026, Sprint 3 · 10 – 15 dic 2026

### Community 85 - "al_cambiar_estado"
Cohesion: 0.12
Nodes (13): error_en_proveedores(), precio_compra_de_referencia(), tipo_real_de_imagen(), vende_por_debajo_del_costo(), _actualizar_precio(), test_hu01_e5_aviso_cuando_se_vende_por_debajo_del_costo(), test_hu01_e5_reconoce_tipos_de_imagen(), test_inventario_e3_al_menos_un_precio() (+5 more)

### Community 87 - "routers/cartera.py"
Cohesion: 0.10
Nodes (13): deudas_de_cliente(), estado_de_cuenta(), estado_de_cuenta_pdf(), listar_deudas(), AbonoSalida, DeudaEnLista, DeudasCliente, EstadoCuenta (+5 more)

### Community 88 - "test_inicio_por_rol.py"
Cohesion: 0.31
Nodes (8): _deuda(), _pedido(), test_inicio_cartera_del_contador(), test_inicio_cuenta_pendientes_de_la_duena(), test_inicio_mismos_datos_para_duena_y_contador(), test_inicio_no_cuenta_agotados_desactivados(), test_inicio_requiere_sesion(), test_inicio_vacio_sin_datos()

### Community 89 - "0004 · Ids enteros que suben de uno en uno"
Cohesion: 0.40
Nodes (5): 0004 · Ids enteros que suben de uno en uno, Alternativas consideradas, Consecuencias, Contexto, Decisión

### Community 90 - "servicios/productos.py"
Cohesion: 0.08
Nodes (18): buscar_cliente(), Conflicto, ErrorCampo, NoEncontrado, AlmacenImagenes, ajustar_existencia(), _ajuste_a_salida(), buscar_productos() (+10 more)

### Community 91 - "buscar_productos"
Cohesion: 0.16
Nodes (7): _cantidad_no_negativa(), CompraNueva, _id(), LineaCompraNueva, LineaLlegadaNueva, _lista(), LlegadaNueva

### Community 92 - "contado_sin_pagar"
Cohesion: 0.29
Nodes (5): contado_sin_pagar(), pedido_en_curso(), test_inicio_duena_ve_contado_sin_pagar_solo_si_sigue_en_curso(), test_inicio_pedido_en_curso_hasta_entregar_o_cerrar(), Inicio por rol (no es una HU)

### Community 93 - "5. Estructura de las pantallas"
Cohesion: 0.50
Nodes (4): 5. Estructura de las pantallas, Aportes de cada HU al Inicio, Configuración (solo Administrador), Paneles por rol

### Community 94 - "Modelo de datos (propuesta inicial)"
Cohesion: 0.12
Nodes (14): require_role(), owner_only_route(), Arquitectura, Autenticación y permisos, Cartera: generación de la deuda (HU10), Decisiones pendientes, Demostración del sprint 1 (no es una HU), Despliegue en Vercel (+6 more)

### Community 96 - "api/conftest.py"
Cohesion: 0.11
Nodes (8): get_settings(), Settings, get_almacen_imagenes(), almacen(), cliente(), contador(), duena(), productos()

### Community 98 - "test_hu05_autorizacion.py"
Cohesion: 0.17
Nodes (25): genera_deuda(), momento_de_deuda(), al_cambiar_estado(), _compras(), _crear(), _credito_esperando_cuota(), _proveedor(), _rubor() (+17 more)

### Community 99 - "test_hu01_clientes.py"
Cohesion: 0.27
Nodes (10): _campos(), test_hu01_cliente_exige_nombre_y_direcciones(), test_hu01_clientes_exige_sesion(), test_hu01_e3_busca_cliente_existente_por_telefono_con_espacios(), test_hu01_e3_registra_cliente_nuevo_y_queda_disponible(), test_hu01_e3_telefono_inexistente_avisa_que_el_cliente_no_existe(), test_hu01_e4_cliente_sin_campo_telefono_no_se_guarda(), test_hu01_e4_cliente_sin_telefono_no_se_guarda() (+2 more)

### Community 102 - "normalizar_telefono"
Cohesion: 0.28
Nodes (4): normalizar_telefono(), telefono_valido(), test_setup_users_migration_creates_three_accounts_with_temporary_password(), test_hu01_e4_telefono_se_normaliza_y_valida()

### Community 106 - "servicios/demo.py"
Cohesion: 0.16
Nodes (9): borrar_demo(), cargar_demo(), ClienteCargado, _ClienteDemo, demo_cargada(), _imagen_png(), _ProductoDemo, ResultadoBorrado (+1 more)

## Knowledge Gaps
- **3 isolated node(s):** `ADR-0003`, `ADR-0003`, `maga-makeup-api`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 746 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Estados del pedido` connect `cuota_inicial_por_fijar` to `Modelo de datos (propuesta inicial)`?**
  _High betweenness centrality (0.268) - this node is a cross-community bridge._
- **What connects `ADR-0003`, `ADR-0003`, `maga-makeup-api` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `routers/clientes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09090909090909091 - nodes in this community are weakly interconnected._
- **Why does `BadgeCompra()` connect `reglas/producto.py` to `api.ts`, `nuevo-pedido.tsx`, `cuota_inicial_por_fijar`, `nuevo-pedido.tsx`, `6. Componentes`?**
  _High betweenness centrality (0.265) - this node is a cross-community bridge._
- **Should `test_autorizacion.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12773109243697478 - nodes in this community are weakly interconnected._
- **Why does `Estados de la compra` connect `cuota_inicial_por_fijar` to `reglas/producto.py`?**
  _High betweenness centrality (0.264) - this node is a cross-community bridge._
- **Should `api.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.07885968159940762 - nodes in this community are weakly interconnected._