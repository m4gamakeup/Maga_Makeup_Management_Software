-- HU16 · Cerrar deuda (RN08). No crea tablas: `deudas.estado` y `deudas.cerrada_en` existen
-- desde HU10. Desde ahora el backend cierra la deuda en la misma transacción del abono que deja
-- su saldo en $0 (`al_saldar_deuda`, backend/servicios/abonos.py).
--
-- Esta migración pone al día los datos que quedaron antes de HU16: deudas abiertas con saldo $0
-- (abonos de HU14 registrados mientras el cierre estaba vacío). Se cierran y, si su pedido ya se
-- entregó, el pedido pasa a Cerrado. Un pedido aún no entregado se cierra al entregarse (E5).

update public.deudas
set estado = 'cerrada',
    cerrada_en = coalesce(
      (select max(a.registrado_en) from public.abonos a where a.deuda_id = deudas.id),
      now()
    )
where estado = 'abierta'
  and saldo = 0;

update public.pedidos p
set estado = 'cerrado'
from public.deudas d
where d.pedido_id = p.id
  and d.estado = 'cerrada'
  and p.estado = 'entregado';
