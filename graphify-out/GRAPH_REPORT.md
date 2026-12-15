# Graph Report - Maga_Makeup_Management_Software  (2026-12-15)

## Corpus Check
- 200 files · ~97,604 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 8 file(s) not represented in the graph (top: (none) 5, .mdc 1, .example 1)

## Summary
- 1959 nodes · 5092 edges · 99 communities (81 shown, 18 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 182 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e83933bf`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- servicios/clientes.py
- routers/auth.py
- backend/auth.py
- schemas/proveedores.py
- nuevo-pedido.tsx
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
- servicios/cartera.py
- crear_pedido
- test_cartera.py
- components.json
- modelos/__init__.py
- Contexto del proyecto Maga Make Up
- package.json
- lista-clientes.tsx
- test_hu10_deudas.py
- dependencies
- engines
- schemas/clientes.py
- Cómo trabajamos
- Reglas de negocio
- db-reset.mjs
- eslint.config.mjs
- CLAUDE.md
- scripts
- estado-cuenta.tsx
- ChangePasswordRequest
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
- lista-deudas.tsx
- maga-makeup-api
- test_clientes_seccion.py
- routers/demo.py
- Reglas para Windsurf
- test_compras.py
- test_inventario.py
- error
- GEMINI.md · Reglas para Gemini
- test_inicio.py
- imagenes.py
- test_pedido.py
- test_demo_sprint1.py
- test_hu02_verificar_inventario.py
- fastapi_testclient
- listar_pedidos
- ListaInventario
- api/conftest.py
- test_inventario_productos.py
- reglas/proveedor.py
- inicio
- servicios/pedidos.py
- Backlog por sprint
- reglas/producto.py
- proxy.ts
- NoEncontrado
- test_inicio_por_rol.py
- 0004 · Ids enteros que suben de uno en uno
- servicios/demo.py
- requiere_cuota_inicial
- db
- Conflicto
- al_cambiar_estado
- test_hu01_clientes.py
- RegistrarCompra

## God Nodes (most connected - your core abstractions)
1. `cn()` - 65 edges
2. `get_session()` - 48 edges
3. `react` - 33 edges
4. `User` - 32 edges
5. `error()` - 30 edges
6. `formatearPesos()` - 30 edges
7. `lucide-react` - 30 edges
8. `Cliente` - 28 edges
9. `Producto` - 27 edges
10. `current_user()` - 27 edges

## Surprising Connections (you probably didn't know these)
- `Sprint 1 · 27 nov – 2 dic 2026` --references--> `al_cambiar_estado()`  [INFERRED]
  docs/backlog.md → backend/servicios/cartera.py
- `Decisión` --references--> `Id`  [INFERRED]
  docs/decisiones/0004-ids-enteros.md → src/lib/api.ts
- `6. Convenciones del código` --references--> `current_user()`  [INFERRED]
  AGENTS.md → backend/auth.py
- `Convenciones` --references--> `current_user()`  [INFERRED]
  CLAUDE.md → backend/auth.py
- `Stack y comandos` --references--> `current_user()`  [INFERRED]
  CLAUDE.md → backend/auth.py

## Import Cycles
- None detected.

## Communities (99 total, 18 thin omitted)

### Community 0 - "servicios/clientes.py"
Cohesion: 0.10
Nodes (14): actualizar_cliente(), buscar_cliente(), buscar_clientes(), listar_clientes(), registrar_cliente(), ver_cliente(), ClienteEnLista, ClienteSalida (+6 more)

### Community 1 - "routers/auth.py"
Cohesion: 0.14
Nodes (18): session_user(), to_current_user(), User, _field_error(), login(), logout(), me(), _set_session_cookie() (+10 more)

### Community 2 - "backend/auth.py"
Cohesion: 0.14
Nodes (4): current_user(), Health, health(), Inventario: editar productos, proveedores y ajustes (no es una HU)

### Community 3 - "schemas/proveedores.py"
Cohesion: 0.20
Nodes (28): _campos(), _compra(), _existencia(), _llegada(), _proveedor_id(), test_hu07_compra_con_proveedor_o_producto_que_no_existe(), test_hu07_compra_no_repite_productos(), test_hu07_compra_que_no_existe() (+20 more)

### Community 4 - "nuevo-pedido.tsx"
Cohesion: 0.08
Nodes (55): lucide-react, react, Errores, MENSAJES, CampoCantidad(), Errores, LineaLlegada, MENSAJES (+47 more)

### Community 5 - "api.ts"
Cohesion: 0.05
Nodes (44): State, TEXTOS, TONOS, COMPRAS, ESTADOS, INVENTARIO, Inventario, Tono (+36 more)

### Community 6 - "servicios/productos.py"
Cohesion: 0.11
Nodes (17): AjusteInventario, AjusteSalida, ErrorCampo, AlmacenImagenes, ajustar_existencia(), _ajuste_a_salida(), buscar_productos(), cambiar_activo() (+9 more)

### Community 7 - "inicio-por-rol.tsx"
Cohesion: 0.10
Nodes (30): PanelLayout(), HomePage(), ApiStatus(), Accion, Carga, DemoSprint1(), cargar(), QUE_MUESTRA (+22 more)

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
Cohesion: 0.14
Nodes (14): get_session(), activar_producto(), ajustar_existencia(), buscar_productos(), desactivar_producto(), editar_producto(), historial_de_ajustes(), imagen_producto() (+6 more)

### Community 12 - "test_hu11_estado_cuenta.py"
Cohesion: 0.07
Nodes (50): CompraEstadoCuenta, EstadoCuenta, _alto_texto(), _compra(), _dato(), _Documento, _en_colombia(), _encabezado() (+42 more)

### Community 13 - "test_auth.py"
Cohesion: 0.17
Nodes (17): require_role(), _login(), test_setup_login_document_with_letters_returns_422_with_message(), test_setup_login_empty_password_returns_422_with_message(), test_setup_login_five_failed_attempts_lock_for_15_minutes(), test_setup_login_inactive_user_cannot_log_in(), test_setup_login_logout_clears_the_cookie(), test_setup_login_me_returns_the_logged_in_user() (+9 more)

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
Cohesion: 0.13
Nodes (14): AbonoSalida, DeudaEnLista, DeudaSalida, DeudasCliente, a_lista(), a_salida(), _cliente(), _cliente_y_deudas() (+6 more)

### Community 18 - "crear_pedido"
Cohesion: 0.25
Nodes (8): ItemInventario, verificar_inventario(), crear_pedido(), _productos_del_pedido(), test_hu02_e1_pedido_sin_faltantes_no_requiere_compra(), test_hu02_e2_pedido_con_un_faltante_requiere_compra(), test_hu02_pedido_sin_productos_no_requiere_compra(), Calcular total (HU03)

### Community 19 - "test_cartera.py"
Cohesion: 0.09
Nodes (26): genera_deuda(), momento_de_deuda(), saldo_cliente(), saldo_inicial(), situacion_estado_cuenta(), valor_compra(), envio_a_cargo_del_cliente(), envio_cargado_al_cliente() (+18 more)

### Community 20 - "components.json"
Cohesion: 0.11
Nodes (17): aliases, components, hooks, lib, ui, utils, iconLibrary, rsc (+9 more)

### Community 21 - "modelos/__init__.py"
Cohesion: 0.17
Nodes (9): Base, Cliente, Compra, DetalleCompra, Deuda, Pedido, ProductoProveedor, Proveedor (+1 more)

### Community 22 - "Contexto del proyecto Maga Make Up"
Cohesion: 0.12
Nodes (17): 10. El equipo, 11. Fuentes y vigencia, 1. El negocio, 2. El problema, 3. La solución (modelo verbal de la solución), 4. Actores y roles, 5. Ciclo de vida de un pedido, 6. Reglas de negocio (+9 more)

### Community 23 - "package.json"
Cohesion: 0.14
Nodes (19): devDependencies, concurrently@10.0.7, tailwindcss@4.3.3, @tailwindcss/turbopack@4.3.3, @types/node@^20, @types/react@^19, @types/react-dom@^19, typescript@^5 (+11 more)

### Community 24 - "lista-clientes.tsx"
Cohesion: 0.06
Nodes (51): ClientesPage(), metadata, metadata, PedidosPage(), Chip(), FormularioCliente(), cambiar(), texto() (+43 more)

### Community 25 - "test_hu10_deudas.py"
Cohesion: 0.25
Nodes (19): _cambiar(), _cuantas(), _pedido(), test_hu10_cliente_inexistente_responde_404(), test_hu10_deudas_exigen_sesion(), test_hu10_e1_credito_menor_100000_genera_deuda_al_entregar(), test_hu10_e1_credito_menor_100000_no_genera_deuda_antes_de_entregar(), test_hu10_e2_credito_desde_100000_genera_deuda_al_pagar_cuota() (+11 more)

### Community 26 - "dependencies"
Cohesion: 0.14
Nodes (14): dependencies, class-variance-authority@0.7.1, clsx@2.1.1, lucide-react@^1.73.0, next@16.4.6, react@19.3.0, react-dom@19.3.0, tailwind-merge@3.7.1 (+6 more)

### Community 29 - "schemas/clientes.py"
Cohesion: 0.16
Nodes (7): normalizar_telefono(), telefono_valido(), ClienteNuevo, validar_telefono(), texto_obligatorio(), texto_opcional(), test_hu01_e4_telefono_se_normaliza_y_valida()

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

### Community 45 - "tokens.py"
Cohesion: 0.11
Nodes (10): logged_in_user(), get_settings(), Settings, create_token(), InvalidToken, password_fingerprint(), read_token(), _secret() (+2 more)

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

### Community 55 - "lista-deudas.tsx"
Cohesion: 0.26
Nodes (10): CarteraPage(), metadata, BuscarCliente(), Busqueda, Carga, ListaDeudas(), EstadoPedido(), ClienteResumen (+2 more)

### Community 64 - "test_clientes_seccion.py"
Cohesion: 0.26
Nodes (16): _campos(), _deuda(), _otro_cliente(), _pedido(), test_clientes_e1_lista_todos_en_orden_alfabetico_con_saldo_de_deudas_abiertas(), test_clientes_e2_sin_clientes_la_lista_viene_vacia(), test_clientes_e3_ver_un_cliente_devuelve_sus_datos(), test_clientes_e4_conservar_el_mismo_telefono_no_es_conflicto() (+8 more)

### Community 65 - "routers/demo.py"
Cohesion: 0.14
Nodes (9): borrar_demo(), cargar_demo(), estado_demo(), _resumen(), DemoBorrada, DemoCargada, EstadoDemo, ClienteResumen (+1 more)

### Community 66 - "Reglas para Windsurf"
Cohesion: 0.22
Nodes (8): 1. La rama `main` es producción, 2. Antes de escribir código, 3. Base de datos, 4. Secretos, datos y WhatsApp, 5. Antes de abrir el PR, 6. Convenciones del código, 7. Límites, Reglas para Windsurf

### Community 67 - "test_compras.py"
Cohesion: 0.06
Nodes (35): error_en_linea_de_llegada(), estado_tras_llegada(), LineaLlegada, llegada_vacia(), primer_repetido(), total_compra(), unidades_faltantes(), unidades_que_suben() (+27 more)

### Community 68 - "test_inventario.py"
Cohesion: 0.14
Nodes (17): DisponibilidadLinea, error_en_ajuste(), esta_agotado(), esta_disponible(), unidades_faltantes(), verificar_linea(), test_hu02_e1_e2_disponible_solo_si_la_existencia_cubre_la_cantidad(), test_hu02_e1_linea_con_existencia_suficiente_queda_disponible() (+9 more)

### Community 69 - "error"
Cohesion: 0.26
Nodes (3): _id_obligatorio(), PedidoNuevo, error()

### Community 70 - "GEMINI.md · Reglas para Gemini"
Cohesion: 0.25
Nodes (8): 1. La rama `main` es producción, 2. Antes de escribir código, 3. Base de datos, 4. Secretos, datos y WhatsApp, 5. Antes de abrir el PR, 6. Convenciones del código, 7. Límites, GEMINI.md · Reglas para Gemini

### Community 71 - "test_inicio.py"
Cohesion: 0.07
Nodes (33): compra_por_recibir(), contado_sin_pagar(), cuota_inicial_por_fijar(), deuda_antigua(), dias_desde(), esperando_cuota_inicial(), necesita_compra(), pedido_en_curso() (+25 more)

### Community 72 - "imagenes.py"
Cohesion: 0.13
Nodes (3): ErrorAlmacen, AlmacenLocal, AlmacenSupabase

### Community 73 - "test_pedido.py"
Cohesion: 0.14
Nodes (18): agrupar_lineas(), calcular_total(), cuota_inicial_valida(), estado_inicial(), estado_pago_inicial(), LineaPedido, requiere_cuota_inicial(), test_hu01_e1_contado_queda_pendiente_de_pago_y_credito_sin_estado_de_pago() (+10 more)

### Community 74 - "test_demo_sprint1.py"
Cohesion: 0.06
Nodes (37): get_engine(), normalize_url(), main(), is_valid_document(), normalize_document(), hash_password(), verify_password(), admin() (+29 more)

### Community 75 - "test_hu02_verificar_inventario.py"
Cohesion: 0.21
Nodes (17): _linea(), _pedido(), test_hu02_consultar_inventario_requiere_sesion(), test_hu02_e1_e2_calculo_previo_muestra_existencias_sin_guardar(), test_hu02_e1_existencias_suficientes_marca_disponible_y_no_requiere_compra(), test_hu02_e1_lista_de_pedidos_muestra_que_no_requiere_compra(), test_hu02_e2_existencia_menor_muestra_existencia_y_faltantes_y_requiere_compra(), test_hu02_e2_filtro_de_pedidos_que_requieren_compra() (+9 more)

### Community 76 - "fastapi_testclient"
Cohesion: 0.08
Nodes (32): ComprasPage(), metadata, Abierta, Carga, Filtro, FILTROS, ListaCompras(), llegada() (+24 more)

### Community 77 - "listar_pedidos"
Cohesion: 0.21
Nodes (3): calcular_pedido(), listar_pedidos(), registrar_pedido()

### Community 78 - "ListaInventario"
Cohesion: 0.16
Nodes (10): InventarioPage(), metadata, estadoDe(), ListaInventario(), accion(), ajustado(), cambiarActivo(), reemplazar() (+2 more)

### Community 79 - "api/conftest.py"
Cohesion: 0.31
Nodes (5): almacen(), cliente(), contador(), duena(), productos()

### Community 80 - "test_inventario_productos.py"
Cohesion: 0.09
Nodes (35): AlmacenEnMemoria, _campos(), test_hu01_busca_productos_por_nombre_o_marca(), test_hu01_e5_imagen_que_no_es_jpg_png_ni_webp_se_rechaza(), test_hu01_e5_precios_deben_ser_mayores_a_cero(), test_hu01_e5_producto_exige_precio_de_compra_y_de_venta(), test_hu01_e5_producto_sin_imagen_no_se_guarda(), test_hu01_e5_proveedor_es_opcional_pero_debe_existir() (+27 more)

### Community 81 - "reglas/proveedor.py"
Cohesion: 0.14
Nodes (7): AjusteNuevo, _DatosProducto, _precio_compra(), PrecioProveedor, ProductoEditado, ProductoNuevo, entero_obligatorio()

### Community 83 - "servicios/pedidos.py"
Cohesion: 0.21
Nodes (13): CalculoPedido, LineaCalculada, LineaNueva, LineaSalida, PedidoEnLista, PedidoParaCalcular, PedidoSalida, a_lista() (+5 more)

### Community 84 - "Backlog por sprint"
Cohesion: 0.40
Nodes (5): Backlog por sprint, Fuera del backlog actual, Sprint 1 · 27 nov – 2 dic 2026, Sprint 2 · 3 – 9 dic 2026, Sprint 3 · 10 – 15 dic 2026

### Community 85 - "reglas/producto.py"
Cohesion: 0.10
Nodes (14): error_en_proveedores(), precio_compra_de_referencia(), tipo_real_de_imagen(), vende_por_debajo_del_costo(), _leer_imagen(), PrecioProveedorSalida, ProveedorSalida, _actualizar_precio() (+6 more)

### Community 87 - "NoEncontrado"
Cohesion: 0.21
Nodes (4): deudas_de_cliente(), estado_de_cuenta(), estado_de_cuenta_pdf(), listar_deudas()

### Community 88 - "test_inicio_por_rol.py"
Cohesion: 0.31
Nodes (8): _deuda(), _pedido(), test_inicio_cartera_del_contador(), test_inicio_cuenta_pendientes_de_la_duena(), test_inicio_mismos_datos_para_duena_y_contador(), test_inicio_no_cuenta_agotados_desactivados(), test_inicio_requiere_sesion(), test_inicio_vacio_sin_datos()

### Community 89 - "0004 · Ids enteros que suben de uno en uno"
Cohesion: 0.40
Nodes (5): 0004 · Ids enteros que suben de uno en uno, Alternativas consideradas, Consecuencias, Contexto, Decisión

### Community 90 - "servicios/demo.py"
Cohesion: 0.11
Nodes (13): DetallePedido, Producto, borrar_demo(), cargar_demo(), ClienteCargado, _ClienteDemo, _crear_pedido(), demo_cargada() (+5 more)

### Community 91 - "requiere_cuota_inicial"
Cohesion: 0.16
Nodes (8): _cantidad_no_negativa(), CompraNueva, _id(), LineaCompraNueva, LineaCompraSalida, LineaLlegadaNueva, _lista(), LlegadaNueva

### Community 96 - "db"
Cohesion: 0.33
Nodes (3): client(), db(), settings()

### Community 97 - "Conflicto"
Cohesion: 0.17
Nodes (3): registrar_manejadores(), Conflicto, NoEncontrado

### Community 98 - "al_cambiar_estado"
Cohesion: 0.33
Nodes (6): al_cambiar_estado(), cargar_envio_a_deuda(), _deuda_del_pedido(), generar_deuda(), listar_deudas(), _unidades()

### Community 99 - "test_hu01_clientes.py"
Cohesion: 0.27
Nodes (10): _campos(), test_hu01_cliente_exige_nombre_y_direcciones(), test_hu01_clientes_exige_sesion(), test_hu01_e3_busca_cliente_existente_por_telefono_con_espacios(), test_hu01_e3_registra_cliente_nuevo_y_queda_disponible(), test_hu01_e3_telefono_inexistente_avisa_que_el_cliente_no_existe(), test_hu01_e4_cliente_sin_campo_telefono_no_se_guarda(), test_hu01_e4_cliente_sin_telefono_no_se_guarda() (+2 more)

### Community 105 - "RegistrarCompra"
Cohesion: 0.36
Nodes (6): precioSugerido(), RegistrarCompra(), agregarProducto(), cerrar(), guardar(), reiniciar()

## Knowledge Gaps
- **3 isolated node(s):** `ADR-0003`, `maga-makeup-api`, `ADR-0003`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 729 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **18 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `BadgeCompra()` connect `fastapi_testclient` to `nuevo-pedido.tsx`, `api.ts`, `test_inicio.py`, `Guía de diseño de la interfaz`, `cn`?**
  _High betweenness centrality (0.286) - this node is a cross-community bridge._
- **What connects `ADR-0003`, `maga-makeup-api`, `ADR-0003` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `servicios/clientes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10099573257467995 - nodes in this community are weakly interconnected._
- **Why does `Estados de la compra` connect `test_inicio.py` to `fastapi_testclient`?**
  _High betweenness centrality (0.286) - this node is a cross-community bridge._
- **Should `routers/auth.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._
- **Should `backend/auth.py` be split into smaller, more focused modules?**
  _Cohesion score 0.13793103448275862 - nodes in this community are weakly interconnected._
- **Should `nuevo-pedido.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.07824561403508772 - nodes in this community are weakly interconnected._