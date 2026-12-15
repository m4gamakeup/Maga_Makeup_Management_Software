# Graph Report - maga_makeup_management_software  (2026-12-15)

## Corpus Check
- 253 files · ~137,485 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 8 file(s) not represented in the graph (top: (none) 5, .mdc 1, .example 1)

## Summary
- 2994 nodes · 8632 edges · 127 communities (108 shown, 19 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 296 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `df0d959e`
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
- test_hu13_deudores.py
- Guía de diseño de la interfaz
- steps
- test_hu01_pedidos.py
- get_session
- test_hu11_estado_cuenta.py
- test_auth.py
- test_hu03_calcular_total.py
- db
- compilerOptions
- whatsapp/cliente.py
- api.ts
- test_cartera.py
- components.json
- modelos/__init__.py
- Contexto del proyecto Maga Make Up
- package.json
- cn
- react
- dependencies
- engines
- schemas/despacho.py
- Cómo trabajamos
- Reglas de negocio
- db-reset.mjs
- eslint.config.mjs
- CLAUDE.md
- scripts
- lista-pedidos.tsx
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
- borrar_secreto
- test_inventario.py
- error
- GEMINI.md · Reglas para Gemini
- test_hu08_despacho.py
- ErrorAlmacen
- test_pedido.py
- User
- test_hu02_verificar_inventario.py
- panel-compra.tsx
- estado-cuenta.tsx
- ListaInventario
- servicios/envios.py
- test_inventario_productos.py
- schemas/productos.py
- schemas/pedidos.py
- servicios/pedidos.py
- a_salida
- crear_pedido
- proxy.ts
- servicios/cartera.py
- Pedido
- 0004 · Ids enteros que suben de uno en uno
- test_initial_users.py
- Any
- servicios/proveedores.py
- test_hu04_cuota_inicial.py
- test_hu06_proveedores.py
- test_demo_sprint1.py
- al_cambiar_estado
- validar_abono
- test_autorizacion.py
- test_hu10_deudas.py
- cerrar_deuda_ahora
- logged_in_user
- configuracion.tsx
- credenciales.py
- Modelo de datos (propuesta inicial)
- estado_de_cuenta_pdf
- test_hu12_enviar_estado_cuenta.py
- movimientos_con_saldo
- test_hu01_clientes.py
- enviar_quincena
- Conflicto
- _enviar
- ChangePasswordRequest
- test_hu09_pago_contado.py
- servicios/inicio.py
- servicios/demo.py
- test_envios.py
- genera_deuda
- envio_cargado_al_cliente
- health.py
- fastapi_testclient
- plantillas.py
- client
- reglas/cartera.py
- Backlog por sprint

## God Nodes (most connected - your core abstractions)
1. `cn()` - 90 edges
2. `get_session()` - 70 edges
3. `formatearPesos()` - 55 edges
4. `error()` - 54 edges
5. `Pedido` - 48 edges
6. `Nota()` - 45 edges
7. `al_cambiar_estado()` - 44 edges
8. `react` - 44 edges
9. `Producto` - 42 edges
10. `User` - 41 edges

## Surprising Connections (you probably didn't know these)
- `6. Convenciones del código` --references--> `current_user()`  [INFERRED]
  AGENTS.md → backend/auth.py
- `Stack y comandos` --references--> `current_user()`  [INFERRED]
  CLAUDE.md → backend/auth.py
- `Cartera: generación de la deuda (HU10)` --references--> `current_user()`  [INFERRED]
  docs/arquitectura.md → backend/auth.py
- `Lista de deudores (HU13)` --references--> `current_user()`  [INFERRED]
  docs/arquitectura.md → backend/auth.py
- `Registrar proveedor (HU06)` --references--> `current_user()`  [INFERRED]
  docs/arquitectura.md → backend/auth.py

## Import Cycles
- None detected.

## Communities (127 total, 19 thin omitted)

### Community 0 - "routers/clientes.py"
Cohesion: 0.09
Nodes (17): actualizar_cliente(), buscar_cliente(), buscar_clientes(), listar_clientes(), registrar_cliente(), ver_cliente(), ClienteEnLista, ClienteNuevo (+9 more)

### Community 1 - "servicios/compras.py"
Cohesion: 0.06
Nodes (41): error_en_linea_de_llegada(), estado_tras_llegada(), LineaLlegada, llegada_vacia(), primer_repetido(), total_compra(), unidades_faltantes(), unidades_que_suben() (+33 more)

### Community 2 - "servicios/despacho.py"
Cohesion: 0.09
Nodes (30): condiciones_faltantes(), costo_envio_del_pedido(), envio_que_paga_el_cliente(), estado_tras_despacho(), Faltante, LineaDespacho, listo_para_despachar(), nombre_estado() (+22 more)

### Community 3 - "test_hu07_llegada_productos.py"
Cohesion: 0.20
Nodes (28): _campos(), _compra(), _existencia(), _llegada(), _proveedor_id(), test_hu07_compra_con_proveedor_o_producto_que_no_existe(), test_hu07_compra_no_repite_productos(), test_hu07_compra_que_no_existe() (+20 more)

### Community 4 - "formulario.tsx"
Cohesion: 0.05
Nodes (63): lucide-react, metadata, ProveedoresPage(), Busqueda, Errores, Linea, MENSAJES, Vista (+55 more)

### Community 5 - "inicio-por-rol.tsx"
Cohesion: 0.07
Nodes (44): PanelLayout(), HomePage(), ApiStatus(), State, Accion, Carga, DemoSprint1(), cargar() (+36 more)

### Community 6 - "servicios/productos.py"
Cohesion: 0.07
Nodes (29): tipo_real_de_imagen(), activar_producto(), ajustar_existencia(), buscar_productos(), desactivar_producto(), editar_producto(), historial_de_ajustes(), imagen_producto() (+21 more)

### Community 7 - "test_hu13_deudores.py"
Cohesion: 0.28
Nodes (9): _entregar(), _otra_clienta(), test_hu13_e1_deuda_en_cero_o_cerrada_no_agrega_al_cliente(), test_hu13_e1_deuda_nueva_agrega_al_cliente_con_telefono_y_saldo(), test_hu13_e2_deuda_nueva_no_duplica_al_cliente_y_suma_su_saldo(), test_hu13_e3_la_duena_tambien_consulta_la_lista(), test_hu13_e3_lista_exige_sesion(), test_hu13_e3_lista_muestra_nombre_telefono_local_y_saldo_mayor_primero() (+1 more)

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
Cohesion: 0.09
Nodes (12): current_user(), session_user(), get_session(), me(), registrar_abono(), calcular_pedido(), fijar_cuota_inicial(), listar_pedidos() (+4 more)

### Community 12 - "test_hu11_estado_cuenta.py"
Cohesion: 0.07
Nodes (52): EstadoCuenta, _alto_texto(), _compra(), concepto_movimiento(), _dato(), _Documento, _en_colombia(), _encabezado() (+44 more)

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

### Community 17 - "whatsapp/cliente.py"
Cohesion: 0.08
Nodes (11): get_engine(), normalize_url(), main(), main(), _peticion(), subir_ejemplo(), is_valid_document(), normalize_document() (+3 more)

### Community 18 - "api.ts"
Cohesion: 0.04
Nodes (54): EnviosPage(), metadata, TEXTOS, TONOS, Carga, EnviosWhatsApp(), EstadoQuincena(), Historial() (+46 more)

### Community 19 - "test_cartera.py"
Cohesion: 0.18
Nodes (11): cerrar_pedido_al_entregar(), saldo_inicial(), situacion_estado_cuenta(), test_hu10_e2_cuota_igual_al_total_deja_saldo_cero(), test_hu10_e2_saldo_es_total_menos_cuota(), test_hu10_e5_saldo_del_cliente_suma_sus_deudas_abiertas(), test_hu11_e1_cliente_con_saldo(), test_hu11_e3_cliente_al_dia_cuando_todas_sus_deudas_estan_en_cero() (+3 more)

### Community 20 - "components.json"
Cohesion: 0.11
Nodes (17): aliases, components, hooks, lib, ui, utils, iconLibrary, rsc (+9 more)

### Community 21 - "modelos/__init__.py"
Cohesion: 0.15
Nodes (10): Base, Compra, DetalleCompra, EnvioEstadoCuenta, Pago, AjusteInventario, Producto, ProductoProveedor (+2 more)

### Community 22 - "Contexto del proyecto Maga Make Up"
Cohesion: 0.12
Nodes (17): 10. El equipo, 11. Fuentes y vigencia, 1. El negocio, 2. El problema, 3. La solución (modelo verbal de la solución), 4. Actores y roles, 5. Ciclo de vida de un pedido, 6. Reglas de negocio (+9 more)

### Community 23 - "package.json"
Cohesion: 0.14
Nodes (19): devDependencies, concurrently@10.0.7, tailwindcss@4.3.3, @tailwindcss/turbopack@4.3.3, @types/node@^20, @types/react@^19, @types/react-dom@^19, typescript@^5 (+11 more)

### Community 24 - "cn"
Cohesion: 0.10
Nodes (26): ClientesPage(), metadata, Errores, FormularioCliente(), cambiar(), texto(), MENSAJES, Carga (+18 more)

### Community 25 - "react"
Cohesion: 0.12
Nodes (19): nextConfig, next, react, ChangePasswordPage(), metadata, LoginPage(), metadata, ChangePasswordForm() (+11 more)

### Community 26 - "dependencies"
Cohesion: 0.14
Nodes (14): dependencies, class-variance-authority@0.7.1, clsx@2.1.1, lucide-react@^1.73.0, next@16.4.6, react@19.3.0, react-dom@19.3.0, tailwind-merge@3.7.1 (+6 more)

### Community 29 - "schemas/despacho.py"
Cohesion: 0.09
Nodes (12): normalizar_telefono(), telefono_valido(), error_en_productos_ofrecidos(), normalizar_telefono_proveedor(), productos_que_quedarian_sin_precio(), telefono_proveedor_valido(), ProductoOfrecido, test_hu01_e4_telefono_se_normaliza_y_valida() (+4 more)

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

### Community 36 - "lista-pedidos.tsx"
Cohesion: 0.09
Nodes (32): metadata, PedidosPage(), AccionCuota, accionCuota(), aCampoFecha(), Campos, Carga, Dato() (+24 more)

### Community 37 - "test_hu14_abonos.py"
Cohesion: 0.18
Nodes (26): _abonar(), deuda(), _deuda(), _mensaje(), test_hu14_abono_no_toca_otras_deudas(), test_hu14_borrar_la_demo_tambien_borra_sus_abonos(), test_hu14_deuda_cerrada_no_recibe_abonos(), test_hu14_deuda_inexistente() (+18 more)

### Community 38 - "0002 · WhatsApp con la Cloud API de Meta"
Cohesion: 0.25
Nodes (8): 0002 · WhatsApp con la Cloud API de Meta, Alternativas consideradas, Conexión desde Configuración (15 dic 2026), Consecuencias, Contexto, Cómo funciona, Decisión, Variables de entorno (solo backend)

### Community 39 - "Cuándo usar cada una"
Cohesion: 0.25
Nodes (8): Construir la interfaz, Cuándo usar cada una, Documentar, entregar y operar, Herramientas del repositorio que no son skills, Planear y diseñar, Revisar y depurar, Skills de Claude para este proyecto, WhatsApp (Cloud API de Meta)

### Community 40 - "pull_request_template.md"
Cohesion: 0.25
Nodes (7): Base de datos, Capturas o video, Checklist, Escenarios de aceptación, Historia de usuario, Notas para quien revisa, Qué cambia

### Community 41 - "formato.ts"
Cohesion: 0.11
Nodes (23): CarteraPage(), metadata, BuscarCliente(), Cartera(), Vista, vistaDeLaUrl(), VISTAS, Carga (+15 more)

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
Cohesion: 0.25
Nodes (10): Abono, _abono(), _deuda(), _movimientos(), test_hu15_e1_abono_aparece_con_el_nuevo_saldo(), test_hu15_e2_compra_con_cuota_inicial_muestra_la_cuota_como_movimiento(), test_hu15_e2_nueva_deuda_se_incluye_y_suma_al_saldo_total(), test_hu15_e3_cliente_sin_deudas_no_tiene_movimientos() (+2 more)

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
Cohesion: 0.07
Nodes (53): RegistrarAbono(), nombreEstado(), Campo(), CampoMonto(), ControlSegmentado(), Nota(), propsError(), AjustarExistencia() (+45 more)

### Community 64 - "test_clientes_seccion.py"
Cohesion: 0.26
Nodes (16): _campos(), _deuda(), _otro_cliente(), _pedido(), test_clientes_e1_lista_todos_en_orden_alfabetico_con_saldo_de_deudas_abiertas(), test_clientes_e2_sin_clientes_la_lista_viene_vacia(), test_clientes_e3_ver_un_cliente_devuelve_sus_datos(), test_clientes_e4_conservar_el_mismo_telefono_no_es_conflicto() (+8 more)

### Community 65 - "cargar_demo"
Cohesion: 0.16
Nodes (4): borrar_demo(), cargar_demo(), estado_demo(), _resumen()

### Community 66 - "Reglas para Windsurf"
Cohesion: 0.22
Nodes (8): 1. La rama `main` es producción, 2. Antes de escribir código, 3. Base de datos, 4. Secretos, datos y WhatsApp, 5. Antes de abrir el PR, 6. Convenciones del código, 7. Límites, Reglas para Windsurf

### Community 67 - "borrar_secreto"
Cohesion: 0.17
Nodes (6): borrar_secreto(), enviar_a_cliente(), enviar_quincena(), estado_whatsapp(), probar_conexion(), resumen()

### Community 68 - "test_inventario.py"
Cohesion: 0.13
Nodes (17): DisponibilidadLinea, error_en_ajuste(), esta_agotado(), esta_disponible(), unidades_faltantes(), verificar_linea(), test_hu02_e1_e2_disponible_solo_si_la_existencia_cubre_la_cantidad(), test_hu02_e1_linea_con_existencia_suficiente_queda_disponible() (+9 more)

### Community 69 - "error"
Cohesion: 0.10
Nodes (8): EntregaNueva, _cuota_inicial(), _id_obligatorio(), LineaNueva, PedidoNuevo, entero_obligatorio(), error(), texto_opcional()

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
Cohesion: 0.13
Nodes (20): agrupar_lineas(), calcular_total(), cuota_inicial_valida(), estado_inicial(), estado_pago_inicial(), LineaPedido, puede_fijar_cuota(), requiere_cuota_inicial() (+12 more)

### Community 74 - "User"
Cohesion: 0.12
Nodes (19): to_current_user(), User, _field_error(), login(), logout(), _set_session_cookie(), update_password(), hash_password() (+11 more)

### Community 75 - "test_hu02_verificar_inventario.py"
Cohesion: 0.21
Nodes (17): _linea(), _pedido(), test_hu02_consultar_inventario_requiere_sesion(), test_hu02_e1_e2_calculo_previo_muestra_existencias_sin_guardar(), test_hu02_e1_existencias_suficientes_marca_disponible_y_no_requiere_compra(), test_hu02_e1_lista_de_pedidos_muestra_que_no_requiere_compra(), test_hu02_e2_existencia_menor_muestra_existencia_y_faltantes_y_requiere_compra(), test_hu02_e2_filtro_de_pedidos_que_requieren_compra() (+9 more)

### Community 76 - "panel-compra.tsx"
Cohesion: 0.08
Nodes (37): ComprasPage(), metadata, Chip(), CampoCantidad(), Abierta, Carga, Filtro, FILTROS (+29 more)

### Community 77 - "estado-cuenta.tsx"
Cohesion: 0.10
Nodes (30): EstadoCuentaPage(), instant, metadata, Aviso(), avisoDeCierre(), Carga, Compra(), concepto() (+22 more)

### Community 78 - "ListaInventario"
Cohesion: 0.23
Nodes (8): InventarioPage(), metadata, estadoDe(), ListaInventario(), accion(), ajustado(), cambiarActivo(), reemplazar()

### Community 79 - "servicios/envios.py"
Cohesion: 0.13
Nodes (15): guardar_configuracion(), plantillas(), ClienteOmitido, ConfigWhatsAppNueva, EnvioSalida, EstadoWhatsApp, PlantillaSalida, PruebaConexion (+7 more)

### Community 80 - "test_inventario_productos.py"
Cohesion: 0.09
Nodes (35): AlmacenEnMemoria, _campos(), test_hu01_busca_productos_por_nombre_o_marca(), test_hu01_e5_imagen_que_no_es_jpg_png_ni_webp_se_rechaza(), test_hu01_e5_precios_deben_ser_mayores_a_cero(), test_hu01_e5_producto_exige_precio_de_compra_y_de_venta(), test_hu01_e5_producto_sin_imagen_no_se_guarda(), test_hu01_e5_proveedor_es_opcional_pero_debe_existir() (+27 more)

### Community 81 - "schemas/productos.py"
Cohesion: 0.11
Nodes (8): AjusteNuevo, _DatosProducto, _leer_imagen(), _precio_compra(), PrecioProveedor, PrecioProveedorSalida, ProductoEditado, ProductoNuevo

### Community 82 - "schemas/pedidos.py"
Cohesion: 0.06
Nodes (30): espera_pago_contado(), fecha_pago_valida(), medio_valido(), pago_contado_completo(), pago_cuota_completo(), requiere_comprobante(), valor_pago_contado(), CalculoPedido (+22 more)

### Community 83 - "servicios/pedidos.py"
Cohesion: 0.24
Nodes (10): aviso_autorizacion(), PedidoEnLista, pedido_listo_para_despachar(), a_lista(), _aviso_compra(), _cliente(), listar_pedidos(), obtener_pedido() (+2 more)

### Community 84 - "a_salida"
Cohesion: 0.16
Nodes (9): despachar(), detalle_pedido(), entregar(), guardar_entrega(), verificar_despacho(), PedidoSalida, a_salida(), Convenciones (+1 more)

### Community 85 - "crear_pedido"
Cohesion: 0.26
Nodes (8): ItemInventario, verificar_inventario(), calcular_pedido(), crear_pedido(), _productos_del_pedido(), test_hu02_e1_pedido_sin_faltantes_no_requiere_compra(), test_hu02_e2_pedido_con_un_faltante_requiere_compra(), Calcular total (HU03)

### Community 87 - "servicios/cartera.py"
Cohesion: 0.09
Nodes (26): CompraEstadoCuenta, DeudaEnLista, DeudaSalida, DeudasCliente, Deudor, DemoBorrada, DemoCargada, EstadoDemo (+18 more)

### Community 88 - "Pedido"
Cohesion: 0.19
Nodes (12): Cliente, Deuda, DetallePedido, Pedido, _deuda(), _pedido(), test_inicio_cartera_del_contador(), test_inicio_cuenta_pendientes_de_la_duena() (+4 more)

### Community 89 - "0004 · Ids enteros que suben de uno en uno"
Cohesion: 0.40
Nodes (5): 0004 · Ids enteros que suben de uno en uno, Alternativas consideradas, Consecuencias, Contexto, Decisión

### Community 90 - "test_initial_users.py"
Cohesion: 0.38
Nodes (10): _add_user(), _change(), _login(), test_setup_users_admin_passes_every_role_check(), test_setup_users_change_password_requires_a_session(), test_setup_users_changing_password_unlocks_the_system(), test_setup_users_invalid_new_password_returns_422_on_the_field(), test_setup_users_migration_creates_three_accounts_with_temporary_password() (+2 more)

### Community 91 - "Any"
Cohesion: 0.22
Nodes (5): _cantidad_no_negativa(), _id(), LineaCompraNueva, LineaLlegadaNueva, _lista()

### Community 92 - "servicios/proveedores.py"
Cohesion: 0.07
Nodes (30): error_en_proveedores(), precio_compra_de_referencia(), vende_por_debajo_del_costo(), editar_proveedor(), listar_proveedores(), registrar_proveedor(), ver_proveedor(), ProductoOfrecidoSalida (+22 more)

### Community 93 - "test_hu04_cuota_inicial.py"
Cohesion: 0.22
Nodes (25): _cuantos(), _error(), _hoy(), _pago(), _pedido(), test_hu04_e1_cuota_en_rango_al_registrar_queda_esperando_cuota(), test_hu04_e1_cuota_pagada_ya_no_se_cambia(), test_hu04_e1_cuota_se_puede_corregir_mientras_no_se_pague() (+17 more)

### Community 94 - "test_hu06_proveedores.py"
Cohesion: 0.26
Nodes (18): _campos(), _cuantos(), test_hu06_contador_tambien_puede_registrar(), test_hu06_detalle_y_404(), test_hu06_e1_fijo_de_medellin_es_valido(), test_hu06_e1_guarda_productos_que_ofrece(), test_hu06_e1_registro_exitoso_aparece_en_listado(), test_hu06_e2_telefono_duplicado_no_se_guarda() (+10 more)

### Community 95 - "test_demo_sprint1.py"
Cohesion: 0.21
Nodes (15): admin(), _contar(), _estado_de_cuenta(), test_demo_borra_tambien_la_version_con_etiqueta(), test_demo_borrar_quita_solo_lo_de_demostracion(), test_demo_borrar_sin_datos_no_hace_nada(), test_demo_carga_clientes_pedidos_y_deudas(), test_demo_deja_cada_escenario_de_hu10_y_hu11() (+7 more)

### Community 96 - "al_cambiar_estado"
Cohesion: 0.13
Nodes (37): al_cambiar_estado(), _compras(), _crear(), _credito_esperando_cuota(), _proveedor(), _rubor(), test_hu05_e1_contado_que_requiere_compra_queda_autorizado(), test_hu05_e1_credito_menor_a_100000_que_requiere_compra_queda_autorizado() (+29 more)

### Community 97 - "validar_abono"
Cohesion: 0.20
Nodes (9): deuda_saldada(), saldo_tras_abono(), validar_abono(), test_hu14_e1_abono_entre_cero_y_el_saldo_es_valido(), test_hu14_e1_saldo_nuevo_es_saldo_anterior_menos_abono(), test_hu14_e3_abono_igual_al_saldo_salda_la_deuda(), test_hu14_e4_abono_cero_negativo_o_mayor_al_saldo_se_rechaza(), Registrar abono (HU14) (+1 more)

### Community 98 - "test_autorizacion.py"
Cohesion: 0.19
Nodes (16): agrupar_por_proveedor(), aviso_sin_proveedor(), Faltante, LineaCompra, PrecioProveedor, proveedor_mas_barato(), puede_autorizar(), test_hu05_agrupar_por_proveedor() (+8 more)

### Community 99 - "test_hu10_deudas.py"
Cohesion: 0.25
Nodes (19): _cambiar(), _cuantas(), _pedido(), test_hu10_cliente_inexistente_responde_404(), test_hu10_deudas_exigen_sesion(), test_hu10_e1_credito_menor_100000_genera_deuda_al_entregar(), test_hu10_e1_credito_menor_100000_no_genera_deuda_antes_de_entregar(), test_hu10_e2_credito_desde_100000_genera_deuda_al_pagar_cuota() (+11 more)

### Community 100 - "cerrar_deuda_ahora"
Cohesion: 0.20
Nodes (8): cerrar_deuda_ahora(), cerrar_pedido_al_saldar(), al_saldar_deuda(), test_hu16_deuda_ya_cerrada_no_se_vuelve_a_cerrar(), test_hu16_e1_deuda_abierta_en_cero_se_cierra(), test_hu16_e1_pedido_entregado_se_cierra_al_saldar(), test_hu16_e3_deuda_con_saldo_no_se_cierra(), Cerrar deuda (HU16)

### Community 101 - "logged_in_user"
Cohesion: 0.14
Nodes (9): logged_in_user(), create_token(), InvalidToken, password_fingerprint(), read_token(), _secret(), test_setup_ids_old_session_with_uuid_user_id_is_rejected(), test_setup_ids_session_token_carries_the_integer_user_id() (+1 more)

### Community 102 - "configuracion.tsx"
Cohesion: 0.11
Nodes (16): ADR-0002, ConfiguracionPage(), metadata, Carga, Configuracion(), Dato(), Errores, FormConexion() (+8 more)

### Community 103 - "credenciales.py"
Cohesion: 0.13
Nodes (11): get_settings(), Settings, ConfigWhatsApp, borrar_secreto(), cargar(), cifrar(), Credenciales, descifrar() (+3 more)

### Community 104 - "Modelo de datos (propuesta inicial)"
Cohesion: 0.10
Nodes (18): require_role(), owner_only_route(), Arquitectura, Autenticación y permisos, Cartera: generación de la deuda (HU10), Decisiones pendientes, Demostración del sprint 1 (no es una HU), Despliegue en Vercel (+10 more)

### Community 105 - "estado_de_cuenta_pdf"
Cohesion: 0.19
Nodes (5): deudas_de_cliente(), estado_de_cuenta(), estado_de_cuenta_pdf(), lista_deudores(), listar_deudas()

### Community 106 - "test_hu12_enviar_estado_cuenta.py"
Cohesion: 0.08
Nodes (38): admin(), _clienta(), _deuda(), _estado(), _firmar(), laura(), test_hu12_admin_registra_la_conexion_sin_variables_de_entorno(), test_hu12_borrar_token_guardado() (+30 more)

### Community 107 - "movimientos_con_saldo"
Cohesion: 0.18
Nodes (8): es_cargo(), Movimiento, movimientos_con_saldo(), valor_compra(), test_hu11_e1_valor_de_la_compra_incluye_el_envio_cargado(), test_hu15_e1_abono_y_cuota_restan_y_la_compra_suma(), test_hu15_e3_movimientos_por_fecha_con_saldo_acumulado(), Estado de cuenta (HU11)

### Community 108 - "test_hu01_clientes.py"
Cohesion: 0.27
Nodes (10): _campos(), test_hu01_cliente_exige_nombre_y_direcciones(), test_hu01_clientes_exige_sesion(), test_hu01_e3_busca_cliente_existente_por_telefono_con_espacios(), test_hu01_e3_registra_cliente_nuevo_y_queda_disponible(), test_hu01_e3_telefono_inexistente_avisa_que_el_cliente_no_existe(), test_hu01_e4_cliente_sin_campo_telefono_no_se_guarda(), test_hu01_e4_cliente_sin_telefono_no_se_guarda() (+2 more)

### Community 109 - "enviar_quincena"
Cohesion: 0.18
Nodes (17): lista_deudores(), a_salida(), _ahora(), clientes_por_enviar(), enviar_a_cliente(), enviar_quincena(), envios_fallidos(), estado_whatsapp() (+9 more)

### Community 110 - "Conflicto"
Cohesion: 0.08
Nodes (13): saldo_cliente(), registrar_manejadores(), AbonoNuevo, AbonoRegistrado, AbonoSalida, MovimientoEstadoCuenta, a_salida(), abonos_por_deuda() (+5 more)

### Community 111 - "_enviar"
Cohesion: 0.15
Nodes (7): _cliente(), _enviar(), test_hu12_sin_credenciales_el_cliente_real_simula(), WhatsAppDoble, ClienteWhatsApp, ErrorWhatsApp, ResultadoEnvio

### Community 113 - "test_hu09_pago_contado.py"
Cohesion: 0.25
Nodes (17): _en_lista(), _error(), _hoy(), _pago(), _pagos(), _pedido_contado(), test_hu09_e1_pedido_de_contado_nace_pendiente_de_pago(), test_hu09_e2_registrar_pago_marca_el_pedido_pagado() (+9 more)

### Community 114 - "servicios/inicio.py"
Cohesion: 0.06
Nodes (37): compra_por_recibir(), contado_sin_pagar(), cuota_inicial_por_fijar(), deuda_antigua(), dias_desde(), esperando_cuota_inicial(), inicio_de_quincena(), necesita_compra() (+29 more)

### Community 115 - "servicios/demo.py"
Cohesion: 0.12
Nodes (11): borrar_demo(), cargar_demo(), ClienteCargado, _ClienteDemo, _crear_pedido(), demo_cargada(), _imagen_png(), _PedidoDemo (+3 more)

### Community 116 - "test_envios.py"
Cohesion: 0.13
Nodes (12): envio_quincenal_pendiente(), motivo_para_no_enviar(), nuevo_estado_entrega(), recibe_estado_de_cuenta(), telefono_e164(), ultimo_dia_de_cobro(), registrar_estado_entrega(), test_hu12_e1_envio_quincenal_pendiente_hasta_que_se_haga() (+4 more)

### Community 117 - "genera_deuda"
Cohesion: 0.21
Nodes (8): es_deudor(), genera_deuda(), momento_de_deuda(), test_hu10_e1_credito_menor_100000_genera_deuda_al_entregar(), test_hu10_e2_credito_desde_100000_genera_deuda_al_pagar_cuota(), test_hu10_e4_pedido_de_contado_nunca_genera_deuda(), test_hu13_e1_cliente_es_deudor_solo_con_saldo_mayor_a_cero(), test_hu16_e5_pedido_sin_entregar_no_se_cierra_al_saldar()

### Community 118 - "envio_cargado_al_cliente"
Cohesion: 0.31
Nodes (5): envio_a_cargo_del_cliente(), envio_cargado_al_cliente(), test_hu10_envio_con_2_o_mas_unidades_lo_asume_la_duena(), test_hu10_envio_con_menos_de_2_unidades_lo_paga_el_cliente(), test_hu10_sin_costo_de_envio_no_se_carga_nada()

### Community 120 - "fastapi_testclient"
Cohesion: 0.27
Nodes (5): almacen(), cliente(), contador(), duena(), productos()

### Community 122 - "plantillas.py"
Cohesion: 0.20
Nodes (7): definicion_para_meta(), mensaje(), pesos(), Plantilla, plantilla(), texto_con_valores(), Variable

### Community 126 - "reglas/cartera.py"
Cohesion: 0.28
Nodes (5): abono_mayor_que_saldo(), medio_valido(), _pesos(), requiere_comprobante(), test_hu14_e2_solo_efectivo_o_transferencia_bancolombia_o_nequi()

### Community 132 - "Backlog por sprint"
Cohesion: 0.40
Nodes (5): Backlog por sprint, Fuera del backlog actual, Sprint 1 · 27 nov – 2 dic 2026, Sprint 2 · 3 – 9 dic 2026, Sprint 3 · 10 – 15 dic 2026

## Knowledge Gaps
- **4 isolated node(s):** `maga-makeup-api`, `ADR-0002`, `ADR-0003`, `ADR-0003`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1029 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **19 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Estados del pedido` connect `servicios/inicio.py` to `Modelo de datos (propuesta inicial)`?**
  _High betweenness centrality (0.278) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `error()` (e.g. with `login()` and `update_password()`) actually correct?**
  _`error()` has 4 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maga-makeup-api`, `ADR-0002`, `ADR-0003` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `routers/clientes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08974358974358974 - nodes in this community are weakly interconnected._
- **Why does `BadgeCompra()` connect `panel-compra.tsx` to `Guía de diseño de la interfaz`, `cn`, `servicios/inicio.py`, `api.ts`?**
  _High betweenness centrality (0.276) - this node is a cross-community bridge._
- **Should `servicios/compras.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05727848101265823 - nodes in this community are weakly interconnected._
- **Why does `Estados de la compra` connect `servicios/inicio.py` to `panel-compra.tsx`?**
  _High betweenness centrality (0.275) - this node is a cross-community bridge._