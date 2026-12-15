# Graph Report - Maga_Makeup_Management_Software  (2026-12-15)

## Corpus Check
- 248 files · ~132,811 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 8 file(s) not represented in the graph (top: (none) 5, .mdc 1, .example 1)

## Summary
- 2902 nodes · 8317 edges · 134 communities (115 shown, 19 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 279 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `950058dc`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- routers/clientes.py
- servicios/compras.py
- reglas/despacho.py
- test_hu07_llegada_productos.py
- formulario.tsx
- inicio-por-rol.tsx
- servicios/productos.py
- Pedido
- Guía de diseño de la interfaz
- steps
- test_hu01_pedidos.py
- current_user
- test_hu11_estado_cuenta.py
- test_auth.py
- test_hu03_calcular_total.py
- db
- compilerOptions
- imagenes.py
- api.ts
- test_cartera.py
- components.json
- modelos/__init__.py
- Contexto del proyecto Maga Make Up
- package.json
- lista-pedidos.tsx
- cn
- dependencies
- engines
- schemas/proveedores.py
- Cómo trabajamos
- Reglas de negocio
- db-reset.mjs
- eslint.config.mjs
- CLAUDE.md
- scripts
- estado_cuenta_pdf.py
- test_hu14_abonos.py
- 0002 · WhatsApp con la Cloud API de Meta
- Cuándo usar cada una
- pull_request_template.md
- formato.ts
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
- AGENTS.md · Reglas para agentes de IA
- .claude/CLAUDE.md
- formatearPesos
- maga-makeup-api
- test_clientes_seccion.py
- cargar_demo
- Reglas para Windsurf
- User
- test_inventario.py
- error
- GEMINI.md · Reglas para Gemini
- test_hu08_despacho.py
- imagenes.py
- test_pedido.py
- hash_password
- test_hu02_verificar_inventario.py
- cn
- estado-cuenta.tsx
- lista-inventario.tsx
- routers/envios.py
- test_inventario_productos.py
- entero_obligatorio
- cuota_inicial.py
- servicios/pedidos.py
- detalle_pedido
- registrar_pedido
- proxy.ts
- servicios/cartera.py
- DetallePedido
- 0004 · Ids enteros que suben de uno en uno
- test_initial_users.py
- schemas/compras.py
- servicios/proveedores.py
- test_hu04_cuota_inicial.py
- test_hu06_proveedores.py
- test_demo_sprint1.py
- al_cambiar_estado
- formatear_fecha
- servicios/autorizacion.py
- enviar_a_cliente
- texto_opcional
- logged_in_user
- test_inicio.py
- test_hu15_estado_cuenta_actualizado.py
- Arquitectura
- routers/cartera.py
- test_hu12_enviar_estado_cuenta.py
- update_password
- fastapi_testclient
- servicios/envios.py
- Conflicto
- ClienteWhatsApp
- webhook.py
- test_hu09_pago_contado.py
- servicios/inicio.py
- servicios/demo.py
- test_envios.py
- reglas/pago.py
- reglas/producto.py
- schemas/despacho.py
- Cliente
- cuota_inicial_por_fijar
- plantillas.py
- despachar
- test_inicio.py
- _enviar
- db
- inicio
- ListaClientes
- listo_para_despachar
- Backlog por sprint

## God Nodes (most connected - your core abstractions)
1. `cn()` - 90 edges
2. `get_session()` - 67 edges
3. `formatearPesos()` - 54 edges
4. `error()` - 50 edges
5. `Nota()` - 44 edges
6. `react` - 44 edges
7. `Pedido` - 43 edges
8. `Producto` - 41 edges
9. `lucide-react` - 40 edges
10. `User` - 38 edges

## Surprising Connections (you probably didn't know these)
- `Estados de la compra` --references--> `BadgeCompra()`  [INFERRED]
  docs/arquitectura.md → src/components/estado-pedido.tsx
- `Badges de compra` --references--> `BadgeCompra()`  [INFERRED]
  docs/diseno.md → src/components/estado-pedido.tsx
- `Badges de inventario` --references--> `BadgeInventario()`  [INFERRED]
  docs/diseno.md → src/components/estado-pedido.tsx
- `Decisión` --references--> `Id`  [INFERRED]
  docs/decisiones/0004-ids-enteros.md → src/lib/api.ts
- `Registrar proveedor (HU06)` --references--> `current_user()`  [INFERRED]
  docs/arquitectura.md → backend/auth.py

## Import Cycles
- None detected.

## Communities (134 total, 19 thin omitted)

### Community 0 - "routers/clientes.py"
Cohesion: 0.08
Nodes (19): normalizar_telefono(), telefono_valido(), actualizar_cliente(), buscar_cliente(), buscar_clientes(), listar_clientes(), registrar_cliente(), ver_cliente() (+11 more)

### Community 1 - "servicios/compras.py"
Cohesion: 0.07
Nodes (32): error_en_linea_de_llegada(), estado_tras_llegada(), LineaLlegada, llegada_vacia(), primer_repetido(), total_compra(), unidades_faltantes(), unidades_que_suben() (+24 more)

### Community 2 - "reglas/despacho.py"
Cohesion: 0.14
Nodes (15): condiciones_faltantes(), costo_envio_del_pedido(), envio_que_paga_el_cliente(), estado_tras_despacho(), pago_pendiente(), se_puede_despachar(), se_puede_entregar(), _unidades() (+7 more)

### Community 3 - "test_hu07_llegada_productos.py"
Cohesion: 0.20
Nodes (28): _campos(), _compra(), _existencia(), _llegada(), _proveedor_id(), test_hu07_compra_con_proveedor_o_producto_que_no_existe(), test_hu07_compra_no_repite_productos(), test_hu07_compra_que_no_existe() (+20 more)

### Community 4 - "formulario.tsx"
Cohesion: 0.07
Nodes (53): lucide-react, react, Busqueda, Errors, MESSAGES, Errores, FormularioCliente(), MENSAJES (+45 more)

### Community 5 - "inicio-por-rol.tsx"
Cohesion: 0.07
Nodes (40): PanelLayout(), HomePage(), ApiStatus(), Accion, Carga, DemoSprint1(), cargar(), QUE_MUESTRA (+32 more)

### Community 6 - "servicios/productos.py"
Cohesion: 0.13
Nodes (14): AjusteInventario, AjusteSalida, ajustar_existencia(), _ajuste_a_salida(), buscar_productos(), cambiar_activo(), crear_producto(), _duplicado() (+6 more)

### Community 7 - "Pedido"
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

### Community 11 - "current_user"
Cohesion: 0.09
Nodes (12): current_user(), require_role(), session_user(), to_current_user(), me(), registrar_abono(), Health, health() (+4 more)

### Community 12 - "test_hu11_estado_cuenta.py"
Cohesion: 0.18
Nodes (23): _con_deuda(), _deudas_de_laura(), _otro_cliente(), _pedido(), test_hu11_buscar_cliente_incluye_clientes_sin_deudas(), test_hu11_buscar_cliente_no_interpreta_comodines(), test_hu11_buscar_cliente_pide_al_menos_2_caracteres(), test_hu11_buscar_cliente_por_comienzo_del_telefono() (+15 more)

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

### Community 17 - "imagenes.py"
Cohesion: 0.09
Nodes (8): get_settings(), Settings, get_engine(), main(), main(), _peticion(), subir_ejemplo(), _detalle_error()

### Community 18 - "api.ts"
Cohesion: 0.04
Nodes (58): EnviosPage(), metadata, State, TEXTOS, TONOS, Carga, EnviosWhatsApp(), EstadoQuincena() (+50 more)

### Community 19 - "test_cartera.py"
Cohesion: 0.05
Nodes (47): abono_mayor_que_saldo(), deuda_saldada(), es_cargo(), es_deudor(), genera_deuda(), medio_valido(), momento_de_deuda(), Movimiento (+39 more)

### Community 20 - "components.json"
Cohesion: 0.11
Nodes (17): aliases, components, hooks, lib, ui, utils, iconLibrary, rsc (+9 more)

### Community 21 - "modelos/__init__.py"
Cohesion: 0.16
Nodes (9): Base, Abono, Compra, DetalleCompra, EnvioEstadoCuenta, Pedido, Producto, Proveedor (+1 more)

### Community 22 - "Contexto del proyecto Maga Make Up"
Cohesion: 0.12
Nodes (17): 10. El equipo, 11. Fuentes y vigencia, 1. El negocio, 2. El problema, 3. La solución (modelo verbal de la solución), 4. Actores y roles, 5. Ciclo de vida de un pedido, 6. Reglas de negocio (+9 more)

### Community 23 - "package.json"
Cohesion: 0.14
Nodes (19): devDependencies, concurrently@10.0.7, tailwindcss@4.3.3, @tailwindcss/turbopack@4.3.3, @types/node@^20, @types/react@^19, @types/react-dom@^19, typescript@^5 (+11 more)

### Community 24 - "lista-pedidos.tsx"
Cohesion: 0.08
Nodes (35): metadata, PedidosPage(), pedidoGuardado(), avisoPedidoRegistrado(), AccionCuota, accionCuota(), aCampoFecha(), Campos (+27 more)

### Community 25 - "cn"
Cohesion: 0.09
Nodes (28): ADR-0002, ChangePasswordPage(), metadata, LoginPage(), metadata, ConfiguracionPage(), metadata, ChangePasswordForm() (+20 more)

### Community 26 - "dependencies"
Cohesion: 0.14
Nodes (14): dependencies, class-variance-authority@0.7.1, clsx@2.1.1, lucide-react@^1.73.0, next@16.4.6, react@19.3.0, react-dom@19.3.0, tailwind-merge@3.7.1 (+6 more)

### Community 29 - "schemas/proveedores.py"
Cohesion: 0.12
Nodes (10): error_en_productos_ofrecidos(), normalizar_telefono_proveedor(), productos_que_quedarian_sin_precio(), telefono_proveedor_valido(), ProductoOfrecido, ProveedorNuevo, test_hu06_e1_productos_que_ofrece_son_opcionales_y_sin_repetir(), test_hu06_e2_telefono_se_normaliza_para_detectar_duplicados() (+2 more)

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
Cohesion: 0.18
Nodes (10): Al terminar, Antes de escribir código, Dónde va cada cosa, El proyecto, graphify, Límites, Seguridad: `main` es producción (obligatorio), Skills y herramientas (+2 more)

### Community 35 - "scripts"
Cohesion: 0.15
Nodes (13): scripts, build, db:down, db:migrate, db:new, db:reset, db:up, dev (+5 more)

### Community 36 - "estado_cuenta_pdf.py"
Cohesion: 0.16
Nodes (18): CompraEstadoCuenta, _alto_texto(), _compra(), concepto_movimiento(), _dato(), _Documento, _encabezado(), _fila_valor() (+10 more)

### Community 37 - "test_hu14_abonos.py"
Cohesion: 0.18
Nodes (26): _abonar(), deuda(), _deuda(), _mensaje(), test_hu14_abono_no_toca_otras_deudas(), test_hu14_borrar_la_demo_tambien_borra_sus_abonos(), test_hu14_deuda_cerrada_no_recibe_abonos(), test_hu14_deuda_inexistente() (+18 more)

### Community 38 - "0002 · WhatsApp con la Cloud API de Meta"
Cohesion: 0.29
Nodes (7): 0002 · WhatsApp con la Cloud API de Meta, Alternativas consideradas, Consecuencias, Contexto, Cómo funciona, Decisión, Variables de entorno (solo backend)

### Community 39 - "Cuándo usar cada una"
Cohesion: 0.25
Nodes (8): Construir la interfaz, Cuándo usar cada una, Documentar, entregar y operar, Herramientas del repositorio que no son skills, Planear y diseñar, Revisar y depurar, Skills de Claude para este proyecto, WhatsApp (Cloud API de Meta)

### Community 40 - "pull_request_template.md"
Cohesion: 0.25
Nodes (7): Base de datos, Capturas o video, Checklist, Escenarios de aceptación, Historia de usuario, Notas para quien revisa, Qué cambia

### Community 41 - "formato.ts"
Cohesion: 0.09
Nodes (25): nextConfig, next, CarteraPage(), metadata, BuscarCliente(), Cartera(), Vista, vistaDeLaUrl() (+17 more)

### Community 42 - "historia-usuario.md"
Cohesion: 0.29
Nodes (6): Depende de, E1 · Título, Escenarios de aceptación, Historia, Notas técnicas, Reglas de negocio relacionadas

### Community 43 - "NNNN · Título corto de la decisión"
Cohesion: 0.33
Nodes (5): Alternativas consideradas, Consecuencias, Contexto, Decisión, NNNN · Título corto de la decisión

### Community 44 - "app/layout.tsx"
Cohesion: 0.29
Nodes (4): lora, metadata, poppins, viewport

### Community 45 - "get_session"
Cohesion: 0.12
Nodes (17): get_session(), activar_producto(), ajustar_existencia(), buscar_productos(), desactivar_producto(), editar_producto(), historial_de_ajustes(), imagen_producto() (+9 more)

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
Nodes (51): RegistrarAbono(), precioSugerido(), RegistrarCompra(), agregarProducto(), cerrar(), guardar(), reiniciar(), nombreEstado() (+43 more)

### Community 64 - "test_clientes_seccion.py"
Cohesion: 0.26
Nodes (16): _campos(), _deuda(), _otro_cliente(), _pedido(), test_clientes_e1_lista_todos_en_orden_alfabetico_con_saldo_de_deudas_abiertas(), test_clientes_e2_sin_clientes_la_lista_viene_vacia(), test_clientes_e3_ver_un_cliente_devuelve_sus_datos(), test_clientes_e4_conservar_el_mismo_telefono_no_es_conflicto() (+8 more)

### Community 65 - "cargar_demo"
Cohesion: 0.15
Nodes (7): borrar_demo(), cargar_demo(), estado_demo(), _resumen(), DemoBorrada, DemoCargada, EstadoDemo

### Community 66 - "Reglas para Windsurf"
Cohesion: 0.22
Nodes (8): 1. La rama `main` es producción, 2. Antes de escribir código, 3. Base de datos, 4. Secretos, datos y WhatsApp, 5. Antes de abrir el PR, 6. Convenciones del código, 7. Límites, Reglas para Windsurf

### Community 67 - "User"
Cohesion: 0.13
Nodes (10): logged_in_user(), User, listar_compras(), registrar_compra(), registrar_llegada(), ver_compra(), CompraNueva, CompraSalida (+2 more)

### Community 68 - "test_inventario.py"
Cohesion: 0.13
Nodes (22): DisponibilidadLinea, error_en_ajuste(), esta_agotado(), esta_disponible(), ItemInventario, unidades_faltantes(), verificar_inventario(), verificar_linea() (+14 more)

### Community 69 - "error"
Cohesion: 0.19
Nodes (4): _cuota_inicial(), _id_obligatorio(), PedidoNuevo, error()

### Community 70 - "GEMINI.md · Reglas para Gemini"
Cohesion: 0.25
Nodes (8): 1. La rama `main` es producción, 2. Antes de escribir código, 3. Base de datos, 4. Secretos, datos y WhatsApp, 5. Antes de abrir el PR, 6. Convenciones del código, 7. Límites, GEMINI.md · Reglas para Gemini

### Community 71 - "test_hu08_despacho.py"
Cohesion: 0.20
Nodes (29): _bodega(), _caro(), _domicilio(), labial(), _pedido(), polvo(), test_hu08_e1_asignar_repartidor(), test_hu08_e1_credito_desde_100000_suma_el_envio_a_la_deuda() (+21 more)

### Community 72 - "imagenes.py"
Cohesion: 0.23
Nodes (3): ErrorAlmacen, AlmacenLocal, AlmacenSupabase

### Community 73 - "test_pedido.py"
Cohesion: 0.08
Nodes (31): agrupar_lineas(), calcular_total(), cuota_inicial_valida(), estado_inicial(), estado_pago_inicial(), LineaPedido, puede_fijar_cuota(), requiere_cuota_inicial() (+23 more)

### Community 74 - "hash_password"
Cohesion: 0.10
Nodes (18): normalize_url(), is_valid_document(), normalize_document(), hash_password(), needs_rehash(), verify_password(), _as_utc(), authenticate() (+10 more)

### Community 75 - "test_hu02_verificar_inventario.py"
Cohesion: 0.21
Nodes (17): _linea(), _pedido(), test_hu02_consultar_inventario_requiere_sesion(), test_hu02_e1_e2_calculo_previo_muestra_existencias_sin_guardar(), test_hu02_e1_existencias_suficientes_marca_disponible_y_no_requiere_compra(), test_hu02_e1_lista_de_pedidos_muestra_que_no_requiere_compra(), test_hu02_e2_existencia_menor_muestra_existencia_y_faltantes_y_requiere_compra(), test_hu02_e2_filtro_de_pedidos_que_requieren_compra() (+9 more)

### Community 76 - "cn"
Cohesion: 0.09
Nodes (31): ComprasPage(), metadata, Chip(), CampoCantidad(), Abierta, Carga, Filtro, FILTROS (+23 more)

### Community 77 - "estado-cuenta.tsx"
Cohesion: 0.06
Nodes (51): EstadoCuentaPage(), instant, metadata, metadata, ProveedoresPage(), Aviso(), Carga, Compra() (+43 more)

### Community 78 - "lista-inventario.tsx"
Cohesion: 0.10
Nodes (22): InventarioPage(), metadata, Carga, HistorialAjustes(), Carga, estadoDe(), Filtro, ListaInventario() (+14 more)

### Community 79 - "routers/envios.py"
Cohesion: 0.15
Nodes (12): ClienteOmitido, EnvioSalida, EstadoWhatsApp, PlantillaSalida, PruebaConexion, ResultadoQuincena, ResumenEnvios, UltimoEnvio (+4 more)

### Community 80 - "test_inventario_productos.py"
Cohesion: 0.09
Nodes (35): AlmacenEnMemoria, _campos(), test_hu01_busca_productos_por_nombre_o_marca(), test_hu01_e5_imagen_que_no_es_jpg_png_ni_webp_se_rechaza(), test_hu01_e5_precios_deben_ser_mayores_a_cero(), test_hu01_e5_producto_exige_precio_de_compra_y_de_venta(), test_hu01_e5_producto_sin_imagen_no_se_guarda(), test_hu01_e5_proveedor_es_opcional_pero_debe_existir() (+27 more)

### Community 81 - "entero_obligatorio"
Cohesion: 0.12
Nodes (9): AjusteNuevo, _DatosProducto, _leer_imagen(), _precio_compra(), PrecioProveedor, PrecioProveedorSalida, ProductoEditado, ProductoNuevo (+1 more)

### Community 82 - "cuota_inicial.py"
Cohesion: 0.11
Nodes (14): Pago, registrar_pago_contado(), CuotaInicialNueva, PagoContadoNuevo, PagoContadoSalida, PagoCuotaNuevo, PagoCuotaSalida, PagoSalida (+6 more)

### Community 83 - "servicios/pedidos.py"
Cohesion: 0.17
Nodes (16): CalculoPedido, LineaCalculada, LineaNueva, LineaSalida, PedidoEnLista, PedidoParaCalcular, PedidoSalida, pedido_listo_para_despachar() (+8 more)

### Community 84 - "detalle_pedido"
Cohesion: 0.15
Nodes (7): despachar(), detalle_pedido(), entregar(), guardar_entrega(), verificar_despacho(), Convenciones, Generación de la deuda (HU10)

### Community 85 - "registrar_pedido"
Cohesion: 0.16
Nodes (5): calcular_pedido(), fijar_cuota_inicial(), listar_pedidos(), registrar_pago_cuota_inicial(), registrar_pedido()

### Community 87 - "servicios/cartera.py"
Cohesion: 0.13
Nodes (8): AbonoSalida, a_salida(), abonos_por_deuda(), autorizar_si_corresponde(), avisos_sin_proveedor(), a_salida(), _compra(), _lineas()

### Community 88 - "DetallePedido"
Cohesion: 0.22
Nodes (10): Deuda, DetallePedido, _deuda(), _pedido(), test_inicio_cartera_del_contador(), test_inicio_cuenta_pendientes_de_la_duena(), test_inicio_mismos_datos_para_duena_y_contador(), test_inicio_no_cuenta_agotados_desactivados() (+2 more)

### Community 89 - "0004 · Ids enteros que suben de uno en uno"
Cohesion: 0.40
Nodes (5): 0004 · Ids enteros que suben de uno en uno, Alternativas consideradas, Consecuencias, Contexto, Decisión

### Community 90 - "test_initial_users.py"
Cohesion: 0.31
Nodes (10): _add_user(), _change(), _login(), owner_only_route(), test_setup_users_admin_passes_every_role_check(), test_setup_users_change_password_requires_a_session(), test_setup_users_changing_password_unlocks_the_system(), test_setup_users_invalid_new_password_returns_422_on_the_field() (+2 more)

### Community 91 - "schemas/compras.py"
Cohesion: 0.19
Nodes (6): _cantidad_no_negativa(), _id(), LineaCompraNueva, LineaLlegadaNueva, _lista(), entero_obligatorio()

### Community 92 - "servicios/proveedores.py"
Cohesion: 0.11
Nodes (19): editar_proveedor(), listar_proveedores(), registrar_proveedor(), ver_proveedor(), ProductoOfrecidoSalida, ProveedorDetalle, ProveedorEnLista, _actualizar_referencia() (+11 more)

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
Cohesion: 0.09
Nodes (47): al_cambiar_estado(), cargar_envio_a_deuda(), _cliente_y_deudas(), _deuda_del_pedido(), deudas_de_cliente(), generar_deuda(), listar_deudas(), _saldo_total() (+39 more)

### Community 97 - "formatear_fecha"
Cohesion: 0.21
Nodes (10): _en_colombia(), formatear_fecha(), formatear_fecha_hora(), formatear_telefono(), test_hu11_e2_pdf_tiene_la_misma_informacion_que_la_pantalla(), test_hu11_fecha_en_espanol(), test_hu11_fecha_y_hora_de_consulta(), test_hu11_fechas_de_la_base_de_datos_en_utc_se_muestran_en_hora_de_colombia() (+2 more)

### Community 98 - "servicios/autorizacion.py"
Cohesion: 0.17
Nodes (18): agrupar_por_proveedor(), aviso_autorizacion(), aviso_sin_proveedor(), Faltante, LineaCompra, PrecioProveedor, proveedor_mas_barato(), puede_autorizar() (+10 more)

### Community 99 - "enviar_a_cliente"
Cohesion: 0.21
Nodes (6): enviar_a_cliente(), enviar_quincena(), estado_whatsapp(), plantillas(), probar_conexion(), resumen()

### Community 101 - "logged_in_user"
Cohesion: 0.18
Nodes (8): create_token(), InvalidToken, password_fingerprint(), read_token(), _secret(), test_setup_ids_old_session_with_uuid_user_id_is_rejected(), test_setup_ids_session_token_carries_the_integer_user_id(), test_setup_login_short_secret_cannot_sign_tokens()

### Community 102 - "test_inicio.py"
Cohesion: 0.20
Nodes (9): deuda_antigua(), dias_desde(), inicio_de_quincena(), ultimo_movimiento(), _utc(), test_hu14_quincena_va_del_1_al_15_y_del_16_a_fin_de_mes_en_hora_de_colombia(), test_hu14_sin_abonar_se_mide_desde_el_ultimo_abono(), test_inicio_contador_ve_deudas_de_mas_de_30_dias() (+1 more)

### Community 103 - "test_hu15_estado_cuenta_actualizado.py"
Cohesion: 0.29
Nodes (9): _abono(), _deuda(), _movimientos(), test_hu15_e1_abono_aparece_con_el_nuevo_saldo(), test_hu15_e2_compra_con_cuota_inicial_muestra_la_cuota_como_movimiento(), test_hu15_e2_nueva_deuda_se_incluye_y_suma_al_saldo_total(), test_hu15_e3_cliente_sin_deudas_no_tiene_movimientos(), test_hu15_e3_compras_y_abonos_se_ordenan_por_fecha() (+1 more)

### Community 104 - "Arquitectura"
Cohesion: 0.29
Nodes (7): Arquitectura, Decisiones pendientes, Despliegue en Vercel, Enrutamiento, Entornos y variables, Estructura de carpetas, Vista general

### Community 105 - "routers/cartera.py"
Cohesion: 0.09
Nodes (15): deudas_de_cliente(), estado_de_cuenta(), estado_de_cuenta_pdf(), lista_deudores(), listar_deudas(), AbonoNuevo, AbonoRegistrado, DeudaEnLista (+7 more)

### Community 106 - "test_hu12_enviar_estado_cuenta.py"
Cohesion: 0.17
Nodes (27): admin(), _clienta(), _deuda(), _estado(), _firmar(), laura(), test_hu12_cliente_inexistente_da_404(), test_hu12_configuracion_no_muestra_secretos() (+19 more)

### Community 107 - "update_password"
Cohesion: 0.29
Nodes (5): _field_error(), login(), logout(), _set_session_cookie(), update_password()

### Community 108 - "fastapi_testclient"
Cohesion: 0.27
Nodes (10): _campos(), test_hu01_cliente_exige_nombre_y_direcciones(), test_hu01_clientes_exige_sesion(), test_hu01_e3_busca_cliente_existente_por_telefono_con_espacios(), test_hu01_e3_registra_cliente_nuevo_y_queda_disponible(), test_hu01_e3_telefono_inexistente_avisa_que_el_cliente_no_existe(), test_hu01_e4_cliente_sin_campo_telefono_no_se_guarda(), test_hu01_e4_cliente_sin_telefono_no_se_guarda() (+2 more)

### Community 109 - "servicios/envios.py"
Cohesion: 0.16
Nodes (15): lista_deudores(), _ahora(), clientes_por_enviar(), envios_fallidos(), estado_whatsapp(), _inicio_dia_cobro(), quincena_pendiente(), _quincenales_desde() (+7 more)

### Community 110 - "Conflicto"
Cohesion: 0.12
Nodes (6): registrar_manejadores(), al_saldar_deuda(), registrar_abono(), Conflicto, ErrorCampo, NoEncontrado

### Community 111 - "ClienteWhatsApp"
Cohesion: 0.17
Nodes (5): test_hu12_sin_credenciales_el_cliente_real_simula(), WhatsAppDoble, ClienteWhatsApp, ErrorWhatsApp, ResultadoEnvio

### Community 112 - "webhook.py"
Cohesion: 0.15
Nodes (4): _error(), firma_valida(), recibir(), verificar()

### Community 113 - "test_hu09_pago_contado.py"
Cohesion: 0.25
Nodes (17): _en_lista(), _error(), _hoy(), _pago(), _pagos(), _pedido_contado(), test_hu09_e1_pedido_de_contado_nace_pendiente_de_pago(), test_hu09_e2_registrar_pago_marca_el_pedido_pagado() (+9 more)

### Community 114 - "servicios/inicio.py"
Cohesion: 0.16
Nodes (9): ClienteConSaldo, DeudaAntigua, Inicio, PedidoPorEntregar, ProductoAgotado, _cliente(), _por_entregar(), resumen() (+1 more)

### Community 115 - "servicios/demo.py"
Cohesion: 0.11
Nodes (12): ProductoProveedor, borrar_demo(), cargar_demo(), ClienteCargado, _ClienteDemo, _crear_pedido(), demo_cargada(), _imagen_png() (+4 more)

### Community 116 - "test_envios.py"
Cohesion: 0.15
Nodes (11): envio_quincenal_pendiente(), motivo_para_no_enviar(), nuevo_estado_entrega(), recibe_estado_de_cuenta(), telefono_e164(), ultimo_dia_de_cobro(), test_hu12_e1_envio_quincenal_pendiente_hasta_que_se_haga(), test_hu12_e1_ultimo_dia_de_cobro() (+3 more)

### Community 117 - "reglas/pago.py"
Cohesion: 0.10
Nodes (15): espera_pago_contado(), fecha_pago_valida(), medio_valido(), pago_contado_completo(), pago_cuota_completo(), requiere_comprobante(), valor_pago_contado(), test_hu04_e3_fecha_del_pago_no_es_futura() (+7 more)

### Community 118 - "reglas/producto.py"
Cohesion: 0.18
Nodes (9): error_en_proveedores(), precio_compra_de_referencia(), vende_por_debajo_del_costo(), test_hu01_e5_aviso_cuando_se_vende_por_debajo_del_costo(), test_inventario_e3_al_menos_un_precio(), test_inventario_e3_aviso_de_venta_bajo_costo_usa_el_precio_mas_alto(), test_inventario_e3_precio_de_referencia_es_el_mas_alto_de_los_proveedores(), test_inventario_e3_proveedores_validos() (+1 more)

### Community 119 - "schemas/despacho.py"
Cohesion: 0.38
Nodes (3): CondicionFaltante, FaltanteSalida, VerificacionDespacho

### Community 120 - "Cliente"
Cohesion: 0.23
Nodes (6): Cliente, almacen(), cliente(), contador(), duena(), productos()

### Community 121 - "cuota_inicial_por_fijar"
Cohesion: 0.24
Nodes (8): cuota_inicial_por_fijar(), esperando_cuota_inicial(), test_inicio_duena_ve_pedidos_con_cuota_inicial_por_fijar(), test_inicio_duena_ve_pedidos_esperando_cuota_inicial(), Estados de la compra, Estados del pedido, Inicio por rol (no es una HU), Badges de estado del pedido

### Community 122 - "plantillas.py"
Cohesion: 0.18
Nodes (7): definicion_para_meta(), mensaje(), pesos(), Plantilla, plantilla(), texto_con_valores(), Variable

### Community 123 - "despachar"
Cohesion: 0.27
Nodes (6): nombre_estado(), despachar(), entregar(), guardar_entrega(), _lineas(), obtener()

### Community 124 - "test_inicio.py"
Cohesion: 0.20
Nodes (8): compra_por_recibir(), contado_sin_pagar(), necesita_compra(), pedido_en_curso(), test_inicio_duena_ve_compras_por_recibir(), test_inicio_duena_ve_contado_sin_pagar_solo_si_sigue_en_curso(), test_inicio_duena_ve_pedidos_con_faltantes_en_curso(), test_inicio_pedido_en_curso_hasta_entregar_o_cerrar()

### Community 125 - "_enviar"
Cohesion: 0.24
Nodes (6): a_salida(), _cliente(), _enviar(), enviar_a_cliente(), enviar_quincena(), _usuario_id()

### Community 127 - "db"
Cohesion: 0.33
Nodes (3): client(), db(), settings()

### Community 129 - "ListaClientes"
Cohesion: 0.20
Nodes (6): ClientesPage(), metadata, coincide(), ListaClientes(), normalizar(), Saldo()

### Community 130 - "listo_para_despachar"
Cohesion: 0.27
Nodes (7): Faltante, LineaDespacho, listo_para_despachar(), productos_sin_existencia(), test_hu08_e4_productos_sin_existencia(), test_hu08_listo_para_despachar_exige_pago_existencias_y_condiciones(), Verificar despacho y registrar la entrega (HU08)

### Community 132 - "Backlog por sprint"
Cohesion: 0.40
Nodes (5): Backlog por sprint, Fuera del backlog actual, Sprint 1 · 27 nov – 2 dic 2026, Sprint 2 · 3 – 9 dic 2026, Sprint 3 · 10 – 15 dic 2026

## Knowledge Gaps
- **4 isolated node(s):** `ADR-0002`, `ADR-0003`, `ADR-0003`, `maga-makeup-api`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1004 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **19 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Estados del pedido` connect `cuota_inicial_por_fijar` to `Arquitectura`?**
  _High betweenness centrality (0.265) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `error()` (e.g. with `login()` and `update_password()`) actually correct?**
  _`error()` has 4 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0002`, `ADR-0003`, `ADR-0003` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `routers/clientes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08020050125313283 - nodes in this community are weakly interconnected._
- **Why does `BadgeCompra()` connect `cn` to `Guía de diseño de la interfaz`, `cuota_inicial_por_fijar`, `api.ts`, `cn`?**
  _High betweenness centrality (0.262) - this node is a cross-community bridge._
- **Should `servicios/compras.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07231638418079096 - nodes in this community are weakly interconnected._
- **Why does `Estados de la compra` connect `cuota_inicial_por_fijar` to `cn`?**
  _High betweenness centrality (0.262) - this node is a cross-community bridge._