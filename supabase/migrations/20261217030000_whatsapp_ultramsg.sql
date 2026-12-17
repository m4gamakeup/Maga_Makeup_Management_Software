-- WhatsApp · UltraMsg como proveedor alterno a la Cloud API de Meta.
--
-- Decisión de Sergio (16 dic 2026): la cuenta del portafolio de Meta no se pudo conectar a tiempo
-- para la demostración. Se agrega UltraMsg (ultramsg.com) como segundo proveedor, sin borrar la
-- Cloud API: el Administrador elige en Configuración cuál se usa y puede volver a Meta cuando esté
-- lista. Con UltraMsg no hay plantillas que aprobar: el sistema arma el texto y lo envía con el PDF.
--
-- `proveedor` en null = usar WHATSAPP_PROVIDER de Vercel (y si falta, la Cloud API). El token de
-- UltraMsg se guarda cifrado con la misma llave Fernet que los secretos de Meta.

alter table public.config_whatsapp
  add column proveedor text,
  add column ultramsg_instance_id text,
  add column ultramsg_token_cifrado text,
  add column ultramsg_token_final text,
  add constraint config_whatsapp_proveedor_valido
    check (proveedor is null or proveedor in ('cloud_api', 'ultramsg'));

comment on column public.config_whatsapp.proveedor is
  'Proveedor de WhatsApp: cloud_api (Meta) o ultramsg. Null = el de WHATSAPP_PROVIDER.';
