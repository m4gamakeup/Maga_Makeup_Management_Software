-- HU08 · Verificar despacho (y registrar la entrega). Decisiones de Magdiel (14 dic 2026):
--
-- - La Dueña completa en el pedido las condiciones de entrega (modalidad, dirección si es a
--   domicilio, fecha y hora acordadas, costo de envío) y el repartidor, escrito en el pedido
--   (nombre y teléfono), sin catálogo de mensajeros.
-- - Antes de despachar se verifican el pago (contado pagado, HU09; cuota abonada, HU04), las
--   existencias actuales y las condiciones (CONTEXTO.md). Al despachar o marcar "Listo para
--   recoger" se descuentan las unidades del inventario (tema abierto 8).
-- - Después se registra la entrega ("Entregado"); si es crédito < $100.000 ahí nace la deuda
--   (HU10, backend.servicios.cartera.al_cambiar_estado).

alter table public.pedidos
  add column repartidor_nombre text,
  add column repartidor_telefono text,
  add column despachado_en timestamptz,
  add column despachado_por bigint references public.users (id),
  add column entregado_en timestamptz,
  add constraint pedidos_repartidor_telefono_celular
    check (repartidor_telefono is null or repartidor_telefono ~ '^3[0-9]{9}$');

comment on column public.pedidos.repartidor_nombre is 'Mensajero que lleva el pedido (HU08).';
comment on column public.pedidos.despachado_en is
  'Cuando pasó a Despachado o Listo para recoger y se descontó el inventario (HU08).';
comment on column public.pedidos.entregado_en is 'Cuando se registró la entrega (HU08).';
