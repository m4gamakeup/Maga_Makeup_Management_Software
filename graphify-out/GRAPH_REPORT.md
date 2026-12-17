# Graph Report - Maga_Makeup_Management_Software  (2026-12-17)

## Corpus Check
- 256 files · ~140,507 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 8 file(s) not represented in the graph (top: (none) 5, .mdc 1, .example 1)

## Summary
- 3057 nodes · 8801 edges · 133 communities (114 shown, 19 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 307 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `98bd2d0d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- routers/clientes.py
- servicios/compras.py
- servicios/despacho.py
- test_hu07_llegada_productos.py
- formulario.tsx
- inicio-por-rol.tsx
- servicios/productos.py
- DetallePedido
- Guía de diseño de la interfaz
- steps
- test_hu01_pedidos.py
- get_session
- estado_cuenta_pdf.py
- test_auth.py
- test_hu03_calcular_total.py
- db
- compilerOptions
- create_whatsapp_templates.py
- api.ts
- test_cartera.py
- components.json
- modelos/__init__.py
- Contexto del proyecto Maga Make Up
- package.json
- test_whatsapp_ultramsg.py
- next
- dependencies
- engines
- normalizar_telefono
- Cómo trabajamos
- Reglas de negocio
- db-reset.mjs
- eslint.config.mjs
- CLAUDE.md
- scripts
- detalle-pedido.tsx
- test_hu14_abonos.py
- 0002 · WhatsApp con la Cloud API de Meta
- Cuándo usar cada una
- pull_request_template.md
- formato.ts
- historia-usuario.md
- NNNN · Título corto de la decisión
- app/layout.tsx
- test_hu15_estado_cuenta_actualizado.py
- 0001 · Stack: Next.js + FastAPI + Supabase en un solo proyecto de Vercel
- 0003 · Inicio de sesión propio con número de documento y clave
- Maga Make Up · Gestión de pedidos y estados de cuenta
- Instrucciones para GitHub Copilot
- vercel.json
- pnpm-workspace.yaml
- AGENTS.md · Reglas para agentes de IA
- .claude/CLAUDE.md
- formatearPesos
- maga-makeup-api
- test_clientes_seccion.py
- cargar_demo
- Reglas para Windsurf
- routers/productos.py
- test_inventario.py
- error
- GEMINI.md · Reglas para Gemini
- test_hu08_despacho.py
- NoEncontrado
- test_pedido.py
- User
- test_hu02_verificar_inventario.py
- lista-compras.tsx
- estado-cuenta.tsx
- lista-inventario.tsx
- routers/envios.py
- test_inventario_productos.py
- Any
- schemas/pedidos.py
- servicios/pedidos.py
- test_hu11_estado_cuenta.py
- test_hu16_cerrar_deuda.py
- proxy.ts
- servicios/cartera.py
- test_inicio_por_rol.py
- 0004 · Ids enteros que suben de uno en uno
- test_initial_users.py
- reglas/pago.py
- servicios/proveedores.py
- test_hu04_cuota_inicial.py
- test_hu06_proveedores.py
- test_demo_sprint1.py
- test_hu05_autorizacion.py
- reglas/cartera.py
- servicios/autorizacion.py
- test_hu10_deudas.py
- ErrorWhatsApp
- logged_in_user
- cn
- credenciales.py
- Modelo de datos (propuesta inicial)
- estado_de_cuenta_pdf
- test_hu12_enviar_estado_cuenta.py
- movimientos_con_saldo
- test_hu01_clientes.py
- servicios/envios.py
- schemas/cartera.py
- ClienteWhatsApp
- Conflicto
- test_hu09_pago_contado.py
- servicios/inicio.py
- servicios/demo.py
- test_envios.py
- reglas/producto.py
- envios-whatsapp.tsx
- servicios/clientes.py
- Producto
- ConfigWhatsAppNueva
- plantillas.py
- texto_opcional
- formatear_fecha
- webhook.py
- registrar_compra
- buscar_productos
- test_whatsapp_ultramsg.py
- ProveedorWhatsApp
- Backlog por sprint

## God Nodes (most connected - your core abstractions)
1. `cn()` - 91 edges
2. `get_session()` - 70 edges
3. `error()` - 55 edges
4. `formatearPesos()` - 55 edges
5. `Pedido` - 48 edges
6. `Nota()` - 45 edges
7. `al_cambiar_estado()` - 44 edges
8. `react` - 44 edges
9. `Producto` - 42 edges
10. `User` - 41 edges

## Surprising Connections (you probably didn't know these)
- `Decisión` --references--> `Id`  [INFERRED]
  docs/decisiones/0004-ids-enteros.md → src/lib/api.ts
- `6. Convenciones del código` --references--> `current_user()`  [INFERRED]
  AGENTS.md → backend/auth.py
- `Stack y comandos` --references--> `current_user()`  [INFERRED]
  CLAUDE.md → backend/auth.py
- `Cartera: generación de la deuda (HU10)` --references--> `current_user()`  [INFERRED]
  docs/arquitectura.md → backend/auth.py
- `Lista de deudores (HU13)` --references--> `current_user()`  [INFERRED]
  docs/arquitectura.md → backend/auth.py

## Import Cycles
- None detected.

## Communities (133 total, 19 thin omitted)

### Community 0 - "routers/clientes.py"
Cohesion: 0.12
Nodes (10): actualizar_cliente(), buscar_cliente(), buscar_clientes(), listar_clientes(), registrar_cliente(), ver_cliente(), ClienteNuevo, ClienteSalida (+2 more)

### Community 1 - "servicios/compras.py"
Cohesion: 0.05
Nodes (42): error_en_linea_de_llegada(), estado_tras_llegada(), LineaLlegada, llegada_vacia(), primer_repetido(), total_compra(), unidades_faltantes(), unidades_que_suben() (+34 more)

### Community 2 - "servicios/despacho.py"
Cohesion: 0.11
Nodes (24): condiciones_faltantes(), costo_envio_del_pedido(), envio_que_paga_el_cliente(), estado_tras_despacho(), Faltante, LineaDespacho, listo_para_despachar(), pago_pendiente() (+16 more)

### Community 3 - "test_hu07_llegada_productos.py"
Cohesion: 0.20
Nodes (28): _campos(), _compra(), _existencia(), _llegada(), _proveedor_id(), test_hu07_compra_con_proveedor_o_producto_que_no_existe(), test_hu07_compra_no_repite_productos(), test_hu07_compra_que_no_existe() (+20 more)

### Community 4 - "formulario.tsx"
Cohesion: 0.08
Nodes (51): lucide-react, react, Busqueda, Errors, MESSAGES, Errores, MENSAJES, CampoCantidad() (+43 more)

### Community 5 - "inicio-por-rol.tsx"
Cohesion: 0.10
Nodes (31): HomePage(), ApiStatus(), State, Accion, Carga, DemoSprint1(), cargar(), QUE_MUESTRA (+23 more)

### Community 6 - "servicios/productos.py"
Cohesion: 0.11
Nodes (16): AjusteInventario, tipo_real_de_imagen(), AlmacenImagenes, ajustar_existencia(), _ajuste_a_salida(), buscar_productos(), cambiar_activo(), crear_producto() (+8 more)

### Community 7 - "DetallePedido"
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
Nodes (19): current_user(), get_session(), registrar_abono(), despachar(), detalle_pedido(), entregar(), guardar_entrega(), verificar_despacho() (+11 more)

### Community 12 - "estado_cuenta_pdf.py"
Cohesion: 0.15
Nodes (19): EstadoCuenta, _alto_texto(), _compra(), concepto_movimiento(), _dato(), _Documento, _encabezado(), _fila_valor() (+11 more)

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

### Community 17 - "create_whatsapp_templates.py"
Cohesion: 0.10
Nodes (11): get_engine(), ChangePasswordRequest, LoginRequest, main(), main(), _peticion(), subir_ejemplo(), is_valid_document() (+3 more)

### Community 18 - "api.ts"
Cohesion: 0.04
Nodes (53): ADR-0002, ConfiguracionPage(), metadata, TEXTOS, TONOS, Carga, Configuracion(), Dato() (+45 more)

### Community 19 - "test_cartera.py"
Cohesion: 0.08
Nodes (30): cerrar_deuda_ahora(), cerrar_pedido_al_entregar(), es_deudor(), genera_deuda(), momento_de_deuda(), saldo_inicial(), situacion_estado_cuenta(), valor_compra() (+22 more)

### Community 20 - "components.json"
Cohesion: 0.11
Nodes (17): aliases, components, hooks, lib, ui, utils, iconLibrary, rsc (+9 more)

### Community 21 - "modelos/__init__.py"
Cohesion: 0.24
Nodes (7): Base, Cliente, Compra, DetalleCompra, Deuda, Pedido, Proveedor

### Community 22 - "Contexto del proyecto Maga Make Up"
Cohesion: 0.12
Nodes (17): 10. El equipo, 11. Fuentes y vigencia, 1. El negocio, 2. El problema, 3. La solución (modelo verbal de la solución), 4. Actores y roles, 5. Ciclo de vida de un pedido, 6. Reglas de negocio (+9 more)

### Community 23 - "package.json"
Cohesion: 0.14
Nodes (19): devDependencies, concurrently@10.0.7, tailwindcss@4.3.3, @tailwindcss/turbopack@4.3.3, @types/node@^20, @types/react@^19, @types/react-dom@^19, typescript@^5 (+11 more)

### Community 24 - "test_whatsapp_ultramsg.py"
Cohesion: 0.13
Nodes (10): admin(), peticiones(), urlopen(), Respuesta, test_ultramsg_admin_alterna_entre_cloud_api_y_ultramsg(), test_ultramsg_datos_invalidos(), test_ultramsg_desde_variables_de_entorno(), test_ultramsg_quitar_token_guardado() (+2 more)

### Community 25 - "next"
Cohesion: 0.09
Nodes (26): nextConfig, next, ChangePasswordPage(), metadata, LoginPage(), metadata, PanelLayout(), ChangePasswordForm() (+18 more)

### Community 26 - "dependencies"
Cohesion: 0.14
Nodes (14): dependencies, class-variance-authority@0.7.1, clsx@2.1.1, lucide-react@^1.73.0, next@16.4.6, react@19.3.0, react-dom@19.3.0, tailwind-merge@3.7.1 (+6 more)

### Community 29 - "normalizar_telefono"
Cohesion: 0.33
Nodes (3): normalizar_telefono(), telefono_valido(), test_hu01_e4_telefono_se_normaliza_y_valida()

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
Nodes (10): Al terminar, Antes de escribir código, Dónde va cada cosa, El proyecto, graphify, Límites, Seguridad: `main` es producción (obligatorio), Skills y herramientas (+2 more)

### Community 35 - "scripts"
Cohesion: 0.15
Nodes (13): scripts, build, db:down, db:migrate, db:new, db:reset, db:up, dev (+5 more)

### Community 36 - "detalle-pedido.tsx"
Cohesion: 0.17
Nodes (16): aCampoFecha(), Campos, Carga, Dato(), DatosEntrega(), Despacho(), DetallePedido(), Entregar() (+8 more)

### Community 37 - "test_hu14_abonos.py"
Cohesion: 0.16
Nodes (27): Abono, _abonar(), deuda(), _deuda(), _mensaje(), test_hu14_abono_no_toca_otras_deudas(), test_hu14_borrar_la_demo_tambien_borra_sus_abonos(), test_hu14_deuda_cerrada_no_recibe_abonos() (+19 more)

### Community 38 - "0002 · WhatsApp con la Cloud API de Meta"
Cohesion: 0.22
Nodes (9): 0002 · WhatsApp con la Cloud API de Meta, Alternativas consideradas, Conexión desde Configuración (15 dic 2026), Consecuencias, Contexto, Cómo funciona, Decisión, Proveedor alterno: UltraMsg (16 dic 2026) (+1 more)

### Community 39 - "Cuándo usar cada una"
Cohesion: 0.25
Nodes (8): Construir la interfaz, Cuándo usar cada una, Documentar, entregar y operar, Herramientas del repositorio que no son skills, Planear y diseñar, Revisar y depurar, Skills de Claude para este proyecto, WhatsApp (Cloud API de Meta)

### Community 40 - "pull_request_template.md"
Cohesion: 0.25
Nodes (7): Base de datos, Capturas o video, Checklist, Escenarios de aceptación, Historia de usuario, Notas para quien revisa, Qué cambia

### Community 41 - "formato.ts"
Cohesion: 0.07
Nodes (33): CarteraPage(), metadata, metadata, ProveedoresPage(), BuscarCliente(), Cartera(), Vista, vistaDeLaUrl() (+25 more)

### Community 42 - "historia-usuario.md"
Cohesion: 0.29
Nodes (6): Depende de, E1 · Título, Escenarios de aceptación, Historia, Notas técnicas, Reglas de negocio relacionadas

### Community 43 - "NNNN · Título corto de la decisión"
Cohesion: 0.33
Nodes (5): Alternativas consideradas, Consecuencias, Contexto, Decisión, NNNN · Título corto de la decisión

### Community 44 - "app/layout.tsx"
Cohesion: 0.29
Nodes (4): lora, metadata, poppins, viewport

### Community 45 - "test_hu15_estado_cuenta_actualizado.py"
Cohesion: 0.29
Nodes (9): _abono(), _deuda(), _movimientos(), test_hu15_e1_abono_aparece_con_el_nuevo_saldo(), test_hu15_e2_compra_con_cuota_inicial_muestra_la_cuota_como_movimiento(), test_hu15_e2_nueva_deuda_se_incluye_y_suma_al_saldo_total(), test_hu15_e3_cliente_sin_deudas_no_tiene_movimientos(), test_hu15_e3_compras_y_abonos_se_ordenan_por_fecha() (+1 more)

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

### Community 55 - "formatearPesos"
Cohesion: 0.05
Nodes (65): ClientesPage(), metadata, metadata, PedidosPage(), Chip(), Carga, coincide(), Filtro (+57 more)

### Community 64 - "test_clientes_seccion.py"
Cohesion: 0.26
Nodes (16): _campos(), _deuda(), _otro_cliente(), _pedido(), test_clientes_e1_lista_todos_en_orden_alfabetico_con_saldo_de_deudas_abiertas(), test_clientes_e2_sin_clientes_la_lista_viene_vacia(), test_clientes_e3_ver_un_cliente_devuelve_sus_datos(), test_clientes_e4_conservar_el_mismo_telefono_no_es_conflicto() (+8 more)

### Community 65 - "cargar_demo"
Cohesion: 0.09
Nodes (9): borrar_demo(), cargar_demo(), estado_demo(), _resumen(), Health, health(), DemoBorrada, DemoCargada (+1 more)

### Community 66 - "Reglas para Windsurf"
Cohesion: 0.22
Nodes (8): 1. La rama `main` es producción, 2. Antes de escribir código, 3. Base de datos, 4. Secretos, datos y WhatsApp, 5. Antes de abrir el PR, 6. Convenciones del código, 7. Límites, Reglas para Windsurf

### Community 67 - "routers/productos.py"
Cohesion: 0.16
Nodes (16): activar_producto(), ajustar_existencia(), desactivar_producto(), editar_producto(), historial_de_ajustes(), imagen_producto(), listar_proveedores(), registrar_producto() (+8 more)

### Community 68 - "test_inventario.py"
Cohesion: 0.13
Nodes (21): DisponibilidadLinea, error_en_ajuste(), esta_agotado(), esta_disponible(), ItemInventario, unidades_faltantes(), verificar_inventario(), verificar_linea() (+13 more)

### Community 69 - "error"
Cohesion: 0.14
Nodes (7): _cuota_inicial(), _id_obligatorio(), LineaNueva, PedidoNuevo, PedidoParaCalcular, entero_obligatorio(), error()

### Community 70 - "GEMINI.md · Reglas para Gemini"
Cohesion: 0.25
Nodes (8): 1. La rama `main` es producción, 2. Antes de escribir código, 3. Base de datos, 4. Secretos, datos y WhatsApp, 5. Antes de abrir el PR, 6. Convenciones del código, 7. Límites, GEMINI.md · Reglas para Gemini

### Community 71 - "test_hu08_despacho.py"
Cohesion: 0.20
Nodes (29): _bodega(), _caro(), _domicilio(), labial(), _pedido(), polvo(), test_hu08_e1_asignar_repartidor(), test_hu08_e1_credito_desde_100000_suma_el_envio_a_la_deuda() (+21 more)

### Community 72 - "NoEncontrado"
Cohesion: 0.11
Nodes (5): registrar_manejadores(), ErrorAlmacen, NoEncontrado, AlmacenLocal, AlmacenSupabase

### Community 73 - "test_pedido.py"
Cohesion: 0.10
Nodes (25): agrupar_lineas(), calcular_total(), cuota_inicial_valida(), estado_inicial(), estado_pago_inicial(), LineaPedido, puede_fijar_cuota(), requiere_cuota_inicial() (+17 more)

### Community 74 - "User"
Cohesion: 0.10
Nodes (23): session_user(), to_current_user(), normalize_url(), User, _field_error(), login(), logout(), me() (+15 more)

### Community 75 - "test_hu02_verificar_inventario.py"
Cohesion: 0.21
Nodes (17): _linea(), _pedido(), test_hu02_consultar_inventario_requiere_sesion(), test_hu02_e1_e2_calculo_previo_muestra_existencias_sin_guardar(), test_hu02_e1_existencias_suficientes_marca_disponible_y_no_requiere_compra(), test_hu02_e1_lista_de_pedidos_muestra_que_no_requiere_compra(), test_hu02_e2_existencia_menor_muestra_existencia_y_faltantes_y_requiere_compra(), test_hu02_e2_filtro_de_pedidos_que_requieren_compra() (+9 more)

### Community 76 - "lista-compras.tsx"
Cohesion: 0.07
Nodes (33): ComprasPage(), metadata, Abierta, Carga, Filtro, FILTROS, ListaCompras(), llegada() (+25 more)

### Community 77 - "estado-cuenta.tsx"
Cohesion: 0.14
Nodes (21): EstadoCuentaPage(), instant, metadata, Aviso(), avisoDeCierre(), Carga, Compra(), concepto() (+13 more)

### Community 78 - "lista-inventario.tsx"
Cohesion: 0.10
Nodes (21): InventarioPage(), metadata, Carga, HistorialAjustes(), Carga, estadoDe(), Filtro, ListaInventario() (+13 more)

### Community 79 - "routers/envios.py"
Cohesion: 0.10
Nodes (17): borrar_secreto(), enviar_a_cliente(), enviar_quincena(), estado_whatsapp(), plantillas(), probar_conexion(), resumen(), ClienteOmitido (+9 more)

### Community 80 - "test_inventario_productos.py"
Cohesion: 0.09
Nodes (35): AlmacenEnMemoria, _campos(), test_hu01_busca_productos_por_nombre_o_marca(), test_hu01_e5_imagen_que_no_es_jpg_png_ni_webp_se_rechaza(), test_hu01_e5_precios_deben_ser_mayores_a_cero(), test_hu01_e5_producto_exige_precio_de_compra_y_de_venta(), test_hu01_e5_producto_sin_imagen_no_se_guarda(), test_hu01_e5_proveedor_es_opcional_pero_debe_existir() (+27 more)

### Community 81 - "Any"
Cohesion: 0.18
Nodes (6): _DatosProducto, _leer_imagen(), _precio_compra(), PrecioProveedor, ProductoEditado, ProductoNuevo

### Community 82 - "schemas/pedidos.py"
Cohesion: 0.11
Nodes (16): Pago, requiere_comprobante(), CalculoPedido, CuotaInicialNueva, LineaCalculada, PagoContadoNuevo, PagoContadoSalida, PagoCuotaNuevo (+8 more)

### Community 83 - "servicios/pedidos.py"
Cohesion: 0.40
Nodes (7): PedidoEnLista, a_lista(), _aviso_compra(), _cliente(), listar_pedidos(), obtener_pedido(), _unidades()

### Community 84 - "test_hu11_estado_cuenta.py"
Cohesion: 0.18
Nodes (23): _con_deuda(), _deudas_de_laura(), _otro_cliente(), _pedido(), test_hu11_buscar_cliente_incluye_clientes_sin_deudas(), test_hu11_buscar_cliente_no_interpreta_comodines(), test_hu11_buscar_cliente_pide_al_menos_2_caracteres(), test_hu11_buscar_cliente_por_comienzo_del_telefono() (+15 more)

### Community 85 - "test_hu16_cerrar_deuda.py"
Cohesion: 0.26
Nodes (17): _abonar(), _deuda_con_cuota(), _deuda_entregada(), _deudores(), test_hu16_e1_saldo_en_cero_cierra_deuda_pedido_y_sale_de_deudores(), test_hu16_e1_varios_abonos_hasta_cero_tambien_cierran(), test_hu16_e2_cierra_una_deuda_y_sigue_en_la_lista_con_las_demas(), test_hu16_e3_abono_que_deja_saldo_no_cierra_la_deuda() (+9 more)

### Community 87 - "servicios/cartera.py"
Cohesion: 0.12
Nodes (22): CompraEstadoCuenta, DeudaSalida, DeudasCliente, LineaSalida, a_lista(), a_salida(), al_cambiar_estado(), cargar_envio_a_deuda() (+14 more)

### Community 88 - "test_inicio_por_rol.py"
Cohesion: 0.31
Nodes (8): _deuda(), _pedido(), test_inicio_cartera_del_contador(), test_inicio_cuenta_pendientes_de_la_duena(), test_inicio_mismos_datos_para_duena_y_contador(), test_inicio_no_cuenta_agotados_desactivados(), test_inicio_requiere_sesion(), test_inicio_vacio_sin_datos()

### Community 89 - "0004 · Ids enteros que suben de uno en uno"
Cohesion: 0.40
Nodes (5): 0004 · Ids enteros que suben de uno en uno, Alternativas consideradas, Consecuencias, Contexto, Decisión

### Community 90 - "test_initial_users.py"
Cohesion: 0.35
Nodes (10): _add_user(), _change(), _login(), test_setup_users_admin_passes_every_role_check(), test_setup_users_change_password_requires_a_session(), test_setup_users_changing_password_unlocks_the_system(), test_setup_users_invalid_new_password_returns_422_on_the_field(), test_setup_users_migration_creates_three_accounts_with_temporary_password() (+2 more)

### Community 91 - "reglas/pago.py"
Cohesion: 0.12
Nodes (13): espera_pago_contado(), fecha_pago_valida(), medio_valido(), pago_contado_completo(), pago_cuota_completo(), valor_pago_contado(), test_hu04_e3_fecha_del_pago_no_es_futura(), test_hu04_e4_cuota_se_paga_por_su_valor_exacto() (+5 more)

### Community 92 - "servicios/proveedores.py"
Cohesion: 0.06
Nodes (29): error_en_productos_ofrecidos(), normalizar_telefono_proveedor(), productos_que_quedarian_sin_precio(), telefono_proveedor_valido(), editar_proveedor(), listar_proveedores(), registrar_proveedor(), ver_proveedor() (+21 more)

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

### Community 97 - "reglas/cartera.py"
Cohesion: 0.13
Nodes (14): abono_mayor_que_saldo(), deuda_saldada(), medio_valido(), _pesos(), requiere_comprobante(), saldo_tras_abono(), validar_abono(), test_hu14_e1_abono_entre_cero_y_el_saldo_es_valido() (+6 more)

### Community 98 - "servicios/autorizacion.py"
Cohesion: 0.13
Nodes (20): agrupar_por_proveedor(), aviso_autorizacion(), aviso_sin_proveedor(), Faltante, LineaCompra, PrecioProveedor, proveedor_mas_barato(), puede_autorizar() (+12 more)

### Community 99 - "test_hu10_deudas.py"
Cohesion: 0.25
Nodes (19): _cambiar(), _cuantas(), _pedido(), test_hu10_cliente_inexistente_responde_404(), test_hu10_deudas_exigen_sesion(), test_hu10_e1_credito_menor_100000_genera_deuda_al_entregar(), test_hu10_e1_credito_menor_100000_no_genera_deuda_antes_de_entregar(), test_hu10_e2_credito_desde_100000_genera_deuda_al_pagar_cuota() (+11 more)

### Community 100 - "ErrorWhatsApp"
Cohesion: 0.19
Nodes (8): _mensaje(), test_ultramsg_envia_el_pdf_con_el_texto_como_pie(), test_ultramsg_error_del_proveedor_se_informa_en_espanol(), test_ultramsg_probar_conexion(), test_ultramsg_probar_conexion_sin_vincular(), test_ultramsg_sin_credenciales_queda_en_modo_prueba(), ClienteUltraMsg, _detalle_error()

### Community 101 - "logged_in_user"
Cohesion: 0.13
Nodes (9): logged_in_user(), create_token(), InvalidToken, password_fingerprint(), read_token(), _secret(), test_setup_ids_old_session_with_uuid_user_id_is_rejected(), test_setup_ids_session_token_carries_the_integer_user_id() (+1 more)

### Community 102 - "cn"
Cohesion: 0.06
Nodes (43): DeudaAbonable, Errores, MEDIOS, MENSAJES, RegistrarAbono(), FormularioCliente(), cambiar(), texto() (+35 more)

### Community 103 - "credenciales.py"
Cohesion: 0.12
Nodes (12): get_settings(), Settings, ConfigWhatsApp, borrar_secreto(), cargar(), cifrar(), Credenciales, descifrar() (+4 more)

### Community 104 - "Modelo de datos (propuesta inicial)"
Cohesion: 0.10
Nodes (18): require_role(), owner_only_route(), Arquitectura, Autenticación y permisos, Cartera: generación de la deuda (HU10), Decisiones pendientes, Demostración del sprint 1 (no es una HU), Despliegue en Vercel (+10 more)

### Community 105 - "estado_de_cuenta_pdf"
Cohesion: 0.19
Nodes (5): deudas_de_cliente(), estado_de_cuenta(), estado_de_cuenta_pdf(), lista_deudores(), listar_deudas()

### Community 106 - "test_hu12_enviar_estado_cuenta.py"
Cohesion: 0.14
Nodes (32): admin(), _clienta(), _deuda(), _estado(), _firmar(), laura(), test_hu12_admin_registra_la_conexion_sin_variables_de_entorno(), test_hu12_borrar_token_guardado() (+24 more)

### Community 107 - "movimientos_con_saldo"
Cohesion: 0.29
Nodes (5): es_cargo(), Movimiento, movimientos_con_saldo(), test_hu15_e1_abono_y_cuota_restan_y_la_compra_suma(), test_hu15_e3_movimientos_por_fecha_con_saldo_acumulado()

### Community 108 - "test_hu01_clientes.py"
Cohesion: 0.27
Nodes (10): _campos(), test_hu01_cliente_exige_nombre_y_direcciones(), test_hu01_clientes_exige_sesion(), test_hu01_e3_busca_cliente_existente_por_telefono_con_espacios(), test_hu01_e3_registra_cliente_nuevo_y_queda_disponible(), test_hu01_e3_telefono_inexistente_avisa_que_el_cliente_no_existe(), test_hu01_e4_cliente_sin_campo_telefono_no_se_guarda(), test_hu01_e4_cliente_sin_telefono_no_se_guarda() (+2 more)

### Community 109 - "servicios/envios.py"
Cohesion: 0.15
Nodes (21): EnvioEstadoCuenta, lista_deudores(), a_salida(), _ahora(), _cliente(), clientes_por_enviar(), _enviar(), enviar_a_cliente() (+13 more)

### Community 110 - "schemas/cartera.py"
Cohesion: 0.09
Nodes (16): cerrar_pedido_al_saldar(), saldo_cliente(), AbonoNuevo, AbonoRegistrado, AbonoSalida, DeudaEnLista, Deudor, MovimientoEstadoCuenta (+8 more)

### Community 111 - "ClienteWhatsApp"
Cohesion: 0.17
Nodes (5): test_hu12_sin_credenciales_el_cliente_real_simula(), WhatsAppDoble, ClienteWhatsApp, ErrorWhatsApp, ResultadoEnvio

### Community 112 - "Conflicto"
Cohesion: 0.19
Nodes (8): nombre_estado(), despachar(), entregar(), guardar_entrega(), _lineas(), obtener(), pedido_listo_para_despachar(), Conflicto

### Community 113 - "test_hu09_pago_contado.py"
Cohesion: 0.25
Nodes (17): _en_lista(), _error(), _hoy(), _pago(), _pagos(), _pedido_contado(), test_hu09_e1_pedido_de_contado_nace_pendiente_de_pago(), test_hu09_e2_registrar_pago_marca_el_pedido_pagado() (+9 more)

### Community 114 - "servicios/inicio.py"
Cohesion: 0.06
Nodes (36): compra_por_recibir(), contado_sin_pagar(), cuota_inicial_por_fijar(), deuda_antigua(), dias_desde(), esperando_cuota_inicial(), inicio_de_quincena(), necesita_compra() (+28 more)

### Community 115 - "servicios/demo.py"
Cohesion: 0.11
Nodes (11): borrar_demo(), cargar_demo(), ClienteCargado, _ClienteDemo, _crear_pedido(), demo_cargada(), _imagen_png(), _PedidoDemo (+3 more)

### Community 116 - "test_envios.py"
Cohesion: 0.13
Nodes (12): envio_quincenal_pendiente(), motivo_para_no_enviar(), nuevo_estado_entrega(), recibe_estado_de_cuenta(), telefono_e164(), ultimo_dia_de_cobro(), registrar_estado_entrega(), test_hu12_e1_envio_quincenal_pendiente_hasta_que_se_haga() (+4 more)

### Community 117 - "reglas/producto.py"
Cohesion: 0.18
Nodes (10): error_en_proveedores(), precio_compra_de_referencia(), vende_por_debajo_del_costo(), test_hu01_e5_aviso_cuando_se_vende_por_debajo_del_costo(), test_inventario_e3_al_menos_un_precio(), test_inventario_e3_aviso_de_venta_bajo_costo_usa_el_precio_mas_alto(), test_inventario_e3_precio_de_referencia_es_el_mas_alto_de_los_proveedores(), test_inventario_e3_proveedores_validos() (+2 more)

### Community 118 - "envios-whatsapp.tsx"
Cohesion: 0.18
Nodes (15): EnviosPage(), metadata, Carga, EnviosWhatsApp(), EstadoQuincena(), Historial(), NoAceptan(), plural() (+7 more)

### Community 119 - "servicios/clientes.py"
Cohesion: 0.21
Nodes (7): ClienteEnLista, actualizar_cliente(), buscar(), buscar_por_telefono(), crear_cliente(), listar_con_saldo(), obtener()

### Community 120 - "Producto"
Cohesion: 0.10
Nodes (9): Producto, ProductoProveedor, almacen(), cliente(), contador(), duena(), productos(), client() (+1 more)

### Community 121 - "ConfigWhatsAppNueva"
Cohesion: 0.23
Nodes (3): guardar_configuracion(), ConfigWhatsAppNueva, guardar_conexion()

### Community 122 - "plantillas.py"
Cohesion: 0.18
Nodes (9): test_ultramsg_texto_libre_es_la_plantilla_con_sus_valores(), definicion_para_meta(), mensaje(), pesos(), Plantilla, plantilla(), texto_con_valores(), texto_libre() (+1 more)

### Community 124 - "formatear_fecha"
Cohesion: 0.21
Nodes (10): _en_colombia(), formatear_fecha(), formatear_fecha_hora(), formatear_telefono(), test_hu11_e2_pdf_tiene_la_misma_informacion_que_la_pantalla(), test_hu11_fecha_en_espanol(), test_hu11_fecha_y_hora_de_consulta(), test_hu11_fechas_de_la_base_de_datos_en_utc_se_muestran_en_hora_de_colombia() (+2 more)

### Community 125 - "webhook.py"
Cohesion: 0.16
Nodes (4): _error(), firma_valida(), recibir(), verificar()

### Community 126 - "registrar_compra"
Cohesion: 0.22
Nodes (4): listar_compras(), registrar_compra(), registrar_llegada(), ver_compra()

### Community 129 - "test_whatsapp_ultramsg.py"
Cohesion: 0.15
Nodes (3): test_ultramsg_instancia_con_o_sin_prefijo(), _detalle_error(), normalizar_instancia()

### Community 132 - "Backlog por sprint"
Cohesion: 0.40
Nodes (5): Backlog por sprint, Fuera del backlog actual, Sprint 1 · 27 nov – 2 dic 2026, Sprint 2 · 3 – 9 dic 2026, Sprint 3 · 10 – 15 dic 2026

## Knowledge Gaps
- **4 isolated node(s):** `ADR-0002`, `ADR-0003`, `maga-makeup-api`, `ADR-0003`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1047 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **19 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Estados del pedido` connect `servicios/inicio.py` to `Modelo de datos (propuesta inicial)`?**
  _High betweenness centrality (0.266) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `error()` (e.g. with `login()` and `update_password()`) actually correct?**
  _`error()` has 4 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0002`, `ADR-0003`, `maga-makeup-api` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `routers/clientes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11746031746031746 - nodes in this community are weakly interconnected._
- **Why does `BadgeCompra()` connect `lista-compras.tsx` to `Guía de diseño de la interfaz`, `servicios/inicio.py`, `formulario.tsx`, `cn`?**
  _High betweenness centrality (0.265) - this node is a cross-community bridge._
- **Should `servicios/compras.py` be split into smaller, more focused modules?**
  _Cohesion score 0.051685393258426963 - nodes in this community are weakly interconnected._
- **Why does `Estados de la compra` connect `servicios/inicio.py` to `lista-compras.tsx`?**
  _High betweenness centrality (0.264) - this node is a cross-community bridge._