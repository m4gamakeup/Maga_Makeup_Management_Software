# Graph Report - Maga_Makeup_Management_Software  (2026-12-15)

## Corpus Check
- 183 files · ~86,790 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 8 file(s) not represented in the graph (top: (none) 5, .mdc 1, .example 1)

## Summary
- 1803 nodes · 4615 edges · 90 communities (73 shown, 17 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 140 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `aee4fa9a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- routers/clientes.py
- schemas/clientes.py
- servicios/productos.py
- main.py
- cn
- api.ts
- test_hu15_estado_cuenta_actualizado.py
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
- test_estado_cuenta_pdf.py
- al_cambiar_estado
- components.json
- servicios/cartera.py
- Contexto del proyecto Maga Make Up
- package.json
- lista-pedidos.tsx
- cuota_inicial.py
- dependencies
- engines
- CLAUDE.md
- PedidoNuevo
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
- get_session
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
- routers/demo.py
- Reglas para Windsurf
- nuevo-pedido.tsx
- test_inventario.py
- lista-clientes.tsx
- GEMINI.md · Reglas para Gemini
- servicios/inicio.py
- ErrorAlmacen
- test_pedido.py
- test_hu02_verificar_inventario.py
- test_hu01_clientes.py
- fijar_cuota_inicial
- lista-inventario.tsx
- test_inventario_productos.py
- error
- test_initial_users.py
- Backlog por sprint
- reglas/producto.py
- proxy.ts
- routers/cartera.py
- 0004 · Ids enteros que suben de uno en uno
- servicios/demo.py
- test_inicio_por_rol.py
- Inventario
- db

## God Nodes (most connected - your core abstractions)
1. `cn()` - 56 edges
2. `get_session()` - 34 edges
3. `User` - 30 edges
4. `Cliente` - 30 edges
5. `react` - 30 edges
6. `Pedido` - 29 edges
7. `lucide-react` - 28 edges
8. `formatearPesos()` - 27 edges
9. `Producto` - 26 edges
10. `NuevoPedido()` - 25 edges

## Surprising Connections (you probably didn't know these)
- `Sprint 1 · 27 nov – 2 dic 2026` --references--> `al_cambiar_estado()`  [INFERRED]
  docs/backlog.md → backend/servicios/cartera.py
- `Decisión` --references--> `Id`  [INFERRED]
  docs/decisiones/0004-ids-enteros.md → src/lib/api.ts
- `Despliegue en Vercel` --references--> `main()`  [INFERRED]
  docs/arquitectura.md → backend/scripts/create_user.py
- `Cartera: generación de la deuda (HU10)` --references--> `current_user()`  [INFERRED]
  docs/arquitectura.md → backend/auth.py
- `7. Dinero, fechas y textos` --references--> `formatearFechaHora()`  [INFERRED]
  docs/diseno.md → src/lib/formato.ts

## Import Cycles
- None detected.

## Communities (90 total, 17 thin omitted)

### Community 0 - "routers/clientes.py"
Cohesion: 0.09
Nodes (9): buscar_cliente(), registrar_cliente(), registrar_manejadores(), ClienteSalida, buscar_por_telefono(), crear_cliente(), Conflicto, ErrorCampo (+1 more)

### Community 1 - "schemas/clientes.py"
Cohesion: 0.18
Nodes (5): normalizar_telefono(), telefono_valido(), ClienteNuevo, validar_telefono(), test_hu01_e4_telefono_se_normaliza_y_valida()

### Community 2 - "servicios/productos.py"
Cohesion: 0.10
Nodes (16): tipo_real_de_imagen(), buscar_productos(), imagen_producto(), listar_proveedores(), registrar_producto(), ProductoSalida, ProveedorSalida, AlmacenImagenes (+8 more)

### Community 3 - "main.py"
Cohesion: 0.18
Nodes (26): _abonar(), deuda(), _deuda(), _mensaje(), test_hu14_abono_no_toca_otras_deudas(), test_hu14_borrar_la_demo_tambien_borra_sus_abonos(), test_hu14_deuda_cerrada_no_recibe_abonos(), test_hu14_deuda_inexistente() (+18 more)

### Community 4 - "cn"
Cohesion: 0.10
Nodes (27): BuscarCliente(), RegistrarAbono(), FormularioCliente(), cambiar(), texto(), Campo(), CampoMonto(), ControlSegmentado() (+19 more)

### Community 5 - "api.ts"
Cohesion: 0.05
Nodes (44): TEXTOS, TONOS, Errores, MENSAJES, Busqueda, Calculo, Errores, Existencia() (+36 more)

### Community 6 - "test_hu15_estado_cuenta_actualizado.py"
Cohesion: 0.29
Nodes (9): _abono(), _deuda(), _movimientos(), test_hu15_e1_abono_aparece_con_el_nuevo_saldo(), test_hu15_e2_compra_con_cuota_inicial_muestra_la_cuota_como_movimiento(), test_hu15_e2_nueva_deuda_se_incluye_y_suma_al_saldo_total(), test_hu15_e3_cliente_sin_deudas_no_tiene_movimientos(), test_hu15_e3_compras_y_abonos_se_ordenan_por_fecha() (+1 more)

### Community 7 - "inicio-por-rol.tsx"
Cohesion: 0.11
Nodes (29): HomePage(), ApiStatus(), State, Accion, Carga, DemoSprint1(), cargar(), QUE_MUESTRA (+21 more)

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
Cohesion: 0.10
Nodes (23): AbonoNuevo, AbonoRegistrado, AbonoSalida, CompraEstadoCuenta, DeudaEnLista, DeudaSalida, DeudasCliente, EstadoCuenta (+15 more)

### Community 12 - "estado_cuenta_pdf.py"
Cohesion: 0.18
Nodes (17): _alto_texto(), _compra(), concepto_movimiento(), _dato(), _Documento, _encabezado(), _fila_valor(), formatear_pesos() (+9 more)

### Community 14 - "test_hu03_calcular_total.py"
Cohesion: 0.30
Nodes (15): _calcular(), _campos(), _linea(), test_hu03_calculo_no_guarda_nada(), test_hu03_calculo_requiere_sesion(), test_hu03_calculo_valida_productos_y_cantidades(), test_hu03_e1_producto_repetido_suma_sus_cantidades(), test_hu03_e1_total_es_suma_de_cantidad_por_valor_unitario() (+7 more)

### Community 15 - "db"
Cohesion: 0.12
Nodes (16): environment, healthcheck, image, ports, volumes, POSTGRES_DB, POSTGRES_PASSWORD, POSTGRES_USER (+8 more)

### Community 16 - "compilerOptions"
Cohesion: 0.11
Nodes (18): compilerOptions, allowJs, esModuleInterop, incremental, isolatedModules, jsx, lib, module (+10 more)

### Community 17 - "test_hu10_deudas.py"
Cohesion: 0.05
Nodes (41): abono_mayor_que_saldo(), deuda_saldada(), es_cargo(), genera_deuda(), medio_valido(), momento_de_deuda(), Movimiento, movimientos_con_saldo() (+33 more)

### Community 18 - "test_estado_cuenta_pdf.py"
Cohesion: 0.21
Nodes (9): _en_colombia(), formatear_fecha(), formatear_fecha_hora(), formatear_telefono(), test_hu11_fecha_en_espanol(), test_hu11_fecha_y_hora_de_consulta(), test_hu11_fechas_de_la_base_de_datos_en_utc_se_muestran_en_hora_de_colombia(), test_hu11_pesos_sin_decimales_y_con_punto_de_miles() (+1 more)

### Community 19 - "al_cambiar_estado"
Cohesion: 0.25
Nodes (7): al_cambiar_estado(), cargar_envio_a_deuda(), _cliente_y_deudas(), _deuda_del_pedido(), generar_deuda(), listar_deudas(), _unidades()

### Community 20 - "components.json"
Cohesion: 0.11
Nodes (17): aliases, components, hooks, lib, ui, utils, iconLibrary, rsc (+9 more)

### Community 21 - "servicios/cartera.py"
Cohesion: 0.13
Nodes (14): Base, Abono, Cliente, Deuda, DetallePedido, Pedido, Producto, Proveedor (+6 more)

### Community 22 - "Contexto del proyecto Maga Make Up"
Cohesion: 0.12
Nodes (17): 10. El equipo, 11. Fuentes y vigencia, 1. El negocio, 2. El problema, 3. La solución (modelo verbal de la solución), 4. Actores y roles, 5. Ciclo de vida de un pedido, 6. Reglas de negocio (+9 more)

### Community 23 - "package.json"
Cohesion: 0.13
Nodes (21): devDependencies, concurrently@10.0.7, supabase@3.2.0, tailwindcss@4.3.3, @tailwindcss/turbopack@4.3.3, @types/node@^20, @types/react@^19, @types/react-dom@^19 (+13 more)

### Community 24 - "lista-pedidos.tsx"
Cohesion: 0.08
Nodes (36): ClientesPage(), metadata, metadata, PedidosPage(), Chip(), Carga, coincide(), Filtro (+28 more)

### Community 25 - "cuota_inicial.py"
Cohesion: 0.25
Nodes (19): _cambiar(), _cuantas(), _pedido(), test_hu10_cliente_inexistente_responde_404(), test_hu10_deudas_exigen_sesion(), test_hu10_e1_credito_menor_100000_genera_deuda_al_entregar(), test_hu10_e1_credito_menor_100000_no_genera_deuda_antes_de_entregar(), test_hu10_e2_credito_desde_100000_genera_deuda_al_pagar_cuota() (+11 more)

### Community 26 - "dependencies"
Cohesion: 0.14
Nodes (14): dependencies, class-variance-authority@0.7.1, clsx@2.1.1, lucide-react@^1.73.0, next@16.4.6, react@19.3.0, react-dom@19.3.0, tailwind-merge@3.7.1 (+6 more)

### Community 29 - "PedidoNuevo"
Cohesion: 0.22
Nodes (4): _id_obligatorio(), PedidoNuevo, PedidoParaCalcular, texto_opcional()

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
Cohesion: 0.18
Nodes (10): Al terminar, Antes de escribir código, Convenciones, Dónde va cada cosa, El proyecto, graphify, Límites, Skills y herramientas (+2 more)

### Community 35 - "scripts"
Cohesion: 0.22
Nodes (9): scripts, build, db:migrate, dev, dev:api, dev:next, lint, start (+1 more)

### Community 36 - "estado-cuenta.tsx"
Cohesion: 0.14
Nodes (25): EstadoCuentaPage(), instant, metadata, Aviso(), Carga, Compra(), concepto(), Contenido() (+17 more)

### Community 37 - "test_demo_sprint1.py"
Cohesion: 0.06
Nodes (35): get_engine(), normalize_url(), main(), is_valid_document(), normalize_document(), hash_password(), needs_rehash(), verify_password() (+27 more)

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
Nodes (25): nextConfig, next, ChangePasswordPage(), metadata, LoginPage(), metadata, PanelLayout(), ChangePasswordForm() (+17 more)

### Community 42 - "historia-usuario.md"
Cohesion: 0.29
Nodes (6): Depende de, E1 · Título, Escenarios de aceptación, Historia, Notas técnicas, Reglas de negocio relacionadas

### Community 43 - "NNNN · Título corto de la decisión"
Cohesion: 0.33
Nodes (5): Alternativas consideradas, Consecuencias, Contexto, Decisión, NNNN · Título corto de la decisión

### Community 44 - "app/layout.tsx"
Cohesion: 0.33
Nodes (3): lora, metadata, poppins

### Community 45 - "get_session"
Cohesion: 0.08
Nodes (19): current_user(), logged_in_user(), require_role(), session_user(), to_current_user(), get_session(), User, _field_error() (+11 more)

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
Cohesion: 0.14
Nodes (6): deudas_de_cliente(), estado_de_cuenta(), estado_de_cuenta_pdf(), listar_deudas(), registrar_abono(), nombre_archivo()

### Community 55 - "panel-cliente.tsx"
Cohesion: 0.15
Nodes (18): create_token(), password_fingerprint(), read_token(), _secret(), _login(), test_setup_login_document_with_letters_returns_422_with_message(), test_setup_login_empty_password_returns_422_with_message(), test_setup_login_five_failed_attempts_lock_for_15_minutes() (+10 more)

### Community 64 - "test_clientes_seccion.py"
Cohesion: 0.26
Nodes (16): _campos(), _deuda(), _otro_cliente(), _pedido(), test_clientes_e1_lista_todos_en_orden_alfabetico_con_saldo_de_deudas_abiertas(), test_clientes_e2_sin_clientes_la_lista_viene_vacia(), test_clientes_e3_ver_un_cliente_devuelve_sus_datos(), test_clientes_e4_conservar_el_mismo_telefono_no_es_conflicto() (+8 more)

### Community 65 - "routers/demo.py"
Cohesion: 0.08
Nodes (9): borrar_demo(), cargar_demo(), estado_demo(), _resumen(), Health, health(), DemoBorrada, DemoCargada (+1 more)

### Community 66 - "Reglas para Windsurf"
Cohesion: 0.22
Nodes (8): 1. La rama `main` es producción, 2. Antes de escribir código, 3. Base de datos, 4. Secretos, datos y WhatsApp, 5. Antes de abrir el PR, 6. Convenciones del código, 7. Límites, Reglas para Windsurf

### Community 67 - "nuevo-pedido.tsx"
Cohesion: 0.15
Nodes (13): CarteraPage(), metadata, Carga, ListaDeudas(), EstadoPedido(), DeudaEnLista, fechaCorta, fechaLarga (+5 more)

### Community 68 - "test_inventario.py"
Cohesion: 0.12
Nodes (22): DisponibilidadLinea, error_en_ajuste(), esta_agotado(), esta_disponible(), ItemInventario, unidades_faltantes(), verificar_inventario(), verificar_linea() (+14 more)

### Community 69 - "lista-clientes.tsx"
Cohesion: 0.17
Nodes (24): _con_deuda(), _deudas_de_laura(), _otro_cliente(), _pedido(), test_hu11_buscar_cliente_incluye_clientes_sin_deudas(), test_hu11_buscar_cliente_no_interpreta_comodines(), test_hu11_buscar_cliente_pide_al_menos_2_caracteres(), test_hu11_buscar_cliente_por_comienzo_del_telefono() (+16 more)

### Community 70 - "GEMINI.md · Reglas para Gemini"
Cohesion: 0.25
Nodes (8): 1. La rama `main` es producción, 2. Antes de escribir código, 3. Base de datos, 4. Secretos, datos y WhatsApp, 5. Antes de abrir el PR, 6. Convenciones del código, 7. Límites, GEMINI.md · Reglas para Gemini

### Community 71 - "servicios/inicio.py"
Cohesion: 0.06
Nodes (37): saldo_cliente(), contado_sin_pagar(), cuota_inicial_por_fijar(), deuda_antigua(), dias_desde(), esperando_cuota_inicial(), inicio_de_quincena(), necesita_compra() (+29 more)

### Community 72 - "ErrorAlmacen"
Cohesion: 0.21
Nodes (3): ErrorAlmacen, AlmacenLocal, AlmacenSupabase

### Community 73 - "test_pedido.py"
Cohesion: 0.09
Nodes (25): agrupar_lineas(), calcular_total(), cuota_inicial_valida(), estado_inicial(), estado_pago_inicial(), LineaPedido, requiere_cuota_inicial(), _crear_pedido() (+17 more)

### Community 75 - "test_hu02_verificar_inventario.py"
Cohesion: 0.21
Nodes (17): _linea(), _pedido(), test_hu02_consultar_inventario_requiere_sesion(), test_hu02_e1_e2_calculo_previo_muestra_existencias_sin_guardar(), test_hu02_e1_existencias_suficientes_marca_disponible_y_no_requiere_compra(), test_hu02_e1_lista_de_pedidos_muestra_que_no_requiere_compra(), test_hu02_e2_existencia_menor_muestra_existencia_y_faltantes_y_requiere_compra(), test_hu02_e2_filtro_de_pedidos_que_requieren_compra() (+9 more)

### Community 76 - "test_hu01_clientes.py"
Cohesion: 0.16
Nodes (10): InventarioPage(), metadata, estadoDe(), ListaInventario(), accion(), ajustado(), cambiarActivo(), reemplazar() (+2 more)

### Community 77 - "fijar_cuota_inicial"
Cohesion: 0.11
Nodes (16): calcular_pedido(), listar_pedidos(), registrar_pedido(), CalculoPedido, LineaCalculada, LineaNueva, PedidoEnLista, PedidoSalida (+8 more)

### Community 78 - "lista-inventario.tsx"
Cohesion: 0.12
Nodes (30): lucide-react, react, Busqueda, claseBoton, claseCampo, claseCampoError, NOTAS, Errores (+22 more)

### Community 80 - "test_inventario_productos.py"
Cohesion: 0.09
Nodes (35): AlmacenEnMemoria, _campos(), test_hu01_busca_productos_por_nombre_o_marca(), test_hu01_e5_imagen_que_no_es_jpg_png_ni_webp_se_rechaza(), test_hu01_e5_precios_deben_ser_mayores_a_cero(), test_hu01_e5_producto_exige_precio_de_compra_y_de_venta(), test_hu01_e5_producto_sin_imagen_no_se_guarda(), test_hu01_e5_proveedor_es_opcional_pero_debe_existir() (+27 more)

### Community 81 - "error"
Cohesion: 0.14
Nodes (4): ProductoNuevo, entero_obligatorio(), error(), texto_obligatorio()

### Community 82 - "test_initial_users.py"
Cohesion: 0.44
Nodes (9): _add_user(), _change(), _login(), test_setup_users_admin_passes_every_role_check(), test_setup_users_change_password_requires_a_session(), test_setup_users_changing_password_unlocks_the_system(), test_setup_users_invalid_new_password_returns_422_on_the_field(), test_setup_users_temporary_password_only_allows_me_and_change() (+1 more)

### Community 84 - "Backlog por sprint"
Cohesion: 0.40
Nodes (5): Backlog por sprint, Fuera del backlog actual, Sprint 1 · 27 nov – 2 dic 2026, Sprint 2 · 3 – 9 dic 2026, Sprint 3 · 10 – 15 dic 2026

### Community 85 - "reglas/producto.py"
Cohesion: 0.22
Nodes (3): vende_por_debajo_del_costo(), test_hu01_e5_aviso_cuando_se_vende_por_debajo_del_costo(), test_inventario_e3_aviso_de_venta_bajo_costo_usa_el_precio_mas_alto()

### Community 89 - "0004 · Ids enteros que suben de uno en uno"
Cohesion: 0.40
Nodes (5): 0004 · Ids enteros que suben de uno en uno, Alternativas consideradas, Consecuencias, Contexto, Decisión

### Community 90 - "servicios/demo.py"
Cohesion: 0.15
Nodes (9): borrar_demo(), cargar_demo(), ClienteCargado, _ClienteDemo, demo_cargada(), _imagen_png(), _ProductoDemo, ResultadoBorrado (+1 more)

### Community 92 - "test_inicio_por_rol.py"
Cohesion: 0.11
Nodes (18): _campos(), test_hu01_cliente_exige_nombre_y_direcciones(), test_hu01_clientes_exige_sesion(), test_hu01_e3_busca_cliente_existente_por_telefono_con_espacios(), test_hu01_e3_registra_cliente_nuevo_y_queda_disponible(), test_hu01_e3_telefono_inexistente_avisa_que_el_cliente_no_existe(), test_hu01_e4_cliente_sin_campo_telefono_no_se_guarda(), test_hu01_e4_cliente_sin_telefono_no_se_guarda() (+10 more)

### Community 96 - "db"
Cohesion: 0.33
Nodes (3): client(), db(), settings()

## Knowledge Gaps
- **5 isolated node(s):** `ADR-0003`, `ADR-0003`, `maga-makeup-api`, `viewport`, `Inventario`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 664 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Guía de diseño de la interfaz` connect `Guía de diseño de la interfaz` to `CLAUDE.md`?**
  _High betweenness centrality (0.296) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Cliente` (e.g. with `Deuda` and `Pedido`) actually correct?**
  _`Cliente` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0003`, `ADR-0003`, `maga-makeup-api` to the rest of the system?**
  _5 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `routers/clientes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08636977058029689 - nodes in this community are weakly interconnected._
- **Why does `6. Componentes` connect `Guía de diseño de la interfaz` to `servicios/inicio.py`?**
  _High betweenness centrality (0.252) - this node is a cross-community bridge._
- **Should `servicios/productos.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09745293466223699 - nodes in this community are weakly interconnected._
- **Why does `Badges de estado del pedido` connect `servicios/inicio.py` to `Guía de diseño de la interfaz`?**
  _High betweenness centrality (0.248) - this node is a cross-community bridge._