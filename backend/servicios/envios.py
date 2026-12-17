"""Envío del estado de cuenta por WhatsApp (HU12, RN06, RN07, ADR 0002).

Arma el estado de cuenta y su PDF con lo mismo que HU11/HU15, y lo manda con `backend/whatsapp/`.
Cada intento queda en `envios_estado_cuenta`: enviado, fallido (con el motivo de Meta) o simulado
(modo de prueba). Un fallo con un cliente no detiene el envío de la quincena a los demás.
"""

from datetime import UTC, datetime, timedelta

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from backend.config import get_settings
from backend.modelos import Cliente, EnvioEstadoCuenta, User
from backend.reglas.envios import (
    ENTREGA_ENVIADO,
    ENTREGA_FALLIDO,
    MOTIVO_NO_ACEPTA,
    TIPO_INDIVIDUAL,
    TIPO_QUINCENAL,
    envio_quincenal_pendiente,
    motivo_para_no_enviar,
    motivo_para_no_enviar_a_uno,
    nuevo_estado_entrega,
    telefono_e164,
    ultimo_dia_de_cobro,
)
from backend.schemas.envios import (
    ClienteOmitido,
    ConfigWhatsAppNueva,
    EnvioSalida,
    EstadoWhatsApp,
    PlantillaSalida,
    ResultadoQuincena,
    ResumenEnvios,
    UltimoEnvio,
    VariablePlantilla,
)
from backend.schemas.pedidos import ClienteResumen
from backend.servicios.cartera import estado_de_cuenta, lista_deudores
from backend.servicios.errores import Conflicto, NoEncontrado
from backend.servicios.estado_cuenta_pdf import (
    HORA_COLOMBIA,
    formatear_fecha,
    generar_pdf,
    nombre_archivo,
)
from backend.whatsapp import credenciales, plantillas
from backend.whatsapp.cliente import ErrorWhatsApp, ProveedorWhatsApp

CLIENTE_NO_EXISTE = "El cliente no existe."
SIN_MOVIMIENTOS = "El cliente no tiene compras ni abonos: no hay estado de cuenta para enviar."
NO_ACEPTA = "El cliente no acepta mensajes por WhatsApp. Márcalo en sus datos si ya aceptó."
LIMITE_HISTORIAL = 100
DIAS_FALLIDOS = 15
WEBHOOK_RUTA = "/api/whatsapp/webhook"


def _ahora(ahora: datetime | None) -> datetime:
    return (ahora or datetime.now(HORA_COLOMBIA)).astimezone(HORA_COLOMBIA)


def _cliente(cliente: Cliente) -> ClienteResumen:
    return ClienteResumen(id=cliente.id, nombre=cliente.nombre, telefono=cliente.telefono)


def _utc(fecha: datetime) -> datetime:
    return fecha if fecha.tzinfo else fecha.replace(tzinfo=UTC)


def a_salida(envio: EnvioEstadoCuenta, cliente: Cliente) -> EnvioSalida:
    return EnvioSalida(
        id=envio.id,
        cliente=_cliente(cliente),
        fecha=_utc(envio.fecha),
        saldo_enviado=envio.saldo_enviado,
        tipo=envio.tipo,  # type: ignore[arg-type]
        estado_entrega=envio.estado_entrega,  # type: ignore[arg-type]
        simulado=envio.simulado,
        error=envio.error,
    )


def ultimo_envio(session: Session, cliente_id: int) -> UltimoEnvio | None:
    """HU12 E3: el último estado de cuenta que salió hacia el cliente (los fallidos no cuentan)."""
    envio = session.scalar(
        select(EnvioEstadoCuenta)
        .where(
            EnvioEstadoCuenta.cliente_id == cliente_id,
            EnvioEstadoCuenta.estado_entrega != ENTREGA_FALLIDO,
        )
        .order_by(EnvioEstadoCuenta.fecha.desc(), EnvioEstadoCuenta.id.desc())
        .limit(1)
    )
    if envio is None:
        return None
    return UltimoEnvio(
        fecha=_utc(envio.fecha),
        estado_entrega=envio.estado_entrega,  # type: ignore[arg-type]
        simulado=envio.simulado,
    )


def ultimos_envios(session: Session) -> dict[int, datetime]:
    """Fecha del último envío que salió (no fallido) de cada cliente, para la sección Clientes."""
    filas = session.execute(
        select(EnvioEstadoCuenta.cliente_id, func.max(EnvioEstadoCuenta.fecha))
        .where(EnvioEstadoCuenta.estado_entrega != ENTREGA_FALLIDO)
        .group_by(EnvioEstadoCuenta.cliente_id)
    ).all()
    return {cliente_id: _utc(fecha) for cliente_id, fecha in filas}


def _enviar(
    session: Session,
    whatsapp: ProveedorWhatsApp,
    cliente: Cliente,
    tipo: str,
    usuario_id: int | None,
    ahora: datetime,
) -> EnvioEstadoCuenta:
    """Arma el PDF, lo envía con la plantilla que toca y deja el intento registrado."""
    estado = estado_de_cuenta(session, cliente.id, ahora)
    pdf = generar_pdf(estado)
    archivo = nombre_archivo(estado)
    nombre = cliente.nombre.split()[0] if cliente.nombre.strip() else cliente.nombre
    if tipo == TIPO_QUINCENAL:
        valores = [nombre, formatear_fecha(ahora), plantillas.pesos(estado.saldo_total)]
        mensaje = plantillas.mensaje(plantillas.ESTADO_CUENTA_QUINCENAL, valores, archivo)
    else:
        valores = [nombre, plantillas.pesos(estado.saldo_total)]
        mensaje = plantillas.mensaje(plantillas.ESTADO_CUENTA_ACTUALIZADO, valores, archivo)

    envio = EnvioEstadoCuenta(
        cliente_id=cliente.id,
        fecha=ahora.astimezone(UTC),
        saldo_enviado=estado.saldo_total,
        tipo=tipo,
        enviado_por=usuario_id,
        estado_entrega=ENTREGA_ENVIADO,
        simulado=False,
    )
    try:
        resultado = whatsapp.enviar_documento(
            telefono_e164(cliente.telefono), pdf, archivo, mensaje
        )
        envio.whatsapp_message_id = resultado.message_id
        envio.simulado = resultado.simulado
    except ErrorWhatsApp as error:
        envio.estado_entrega = ENTREGA_FALLIDO
        envio.error = str(error)
    session.add(envio)
    session.flush()
    return envio


def _usuario_id(session: Session, documento: str) -> int | None:
    return session.scalar(select(User.id).where(User.document == documento))


def enviar_a_cliente(
    session: Session,
    whatsapp: ProveedorWhatsApp,
    cliente_id: int,
    documento_usuario: str,
    ahora: datetime | None = None,
) -> EnvioSalida:
    """HU12 E2: envía el estado de cuenta a un solo cliente, con saldo o al día (decisión de
    Sergio, 16 dic 2026). Si el proveedor lo rechaza, el intento queda registrado como fallido y
    se devuelve con su motivo."""
    cliente = session.get(Cliente, cliente_id)
    if cliente is None:
        raise NoEncontrado(CLIENTE_NO_EXISTE)
    ahora = _ahora(ahora)
    situacion = estado_de_cuenta(session, cliente.id, ahora).situacion
    motivo = motivo_para_no_enviar_a_uno(situacion, cliente.acepta_whatsapp)
    if motivo == MOTIVO_NO_ACEPTA:
        raise Conflicto("cliente", NO_ACEPTA)
    if motivo is not None:
        raise Conflicto("cliente", SIN_MOVIMIENTOS)
    envio = _enviar(
        session, whatsapp, cliente, TIPO_INDIVIDUAL, _usuario_id(session, documento_usuario), ahora
    )
    session.commit()
    return a_salida(envio, cliente)


def _quincenales_desde(session: Session, desde: datetime) -> set[int]:
    """Clientes que ya recibieron (sin fallar) el envío de esta quincena."""
    return set(
        session.scalars(
            select(EnvioEstadoCuenta.cliente_id).where(
                EnvioEstadoCuenta.tipo == TIPO_QUINCENAL,
                EnvioEstadoCuenta.estado_entrega != ENTREGA_FALLIDO,
                EnvioEstadoCuenta.fecha >= desde.astimezone(UTC),
            )
        )
    )


def _inicio_dia_cobro(ahora: datetime) -> datetime:
    dia = ultimo_dia_de_cobro(ahora.date())
    return datetime(dia.year, dia.month, dia.day, tzinfo=HORA_COLOMBIA)


def enviar_quincena(
    session: Session,
    whatsapp: ProveedorWhatsApp,
    documento_usuario: str,
    ahora: datetime | None = None,
) -> ResultadoQuincena:
    """HU12 E1, E4: envía el estado de cuenta a cada cliente con saldo que acepta WhatsApp. Los
    que están al día no reciben nada (E4); los que no aceptan WhatsApp o ya lo recibieron esta
    quincena se informan sin enviarles. Volver a enviar solo reintenta los fallidos."""
    ahora = _ahora(ahora)
    usuario_id = _usuario_id(session, documento_usuario)
    ya_enviados = _quincenales_desde(session, _inicio_dia_cobro(ahora))
    enviados: list[EnvioSalida] = []
    fallidos: list[EnvioSalida] = []
    omitidos: list[ClienteOmitido] = []
    for deudor in lista_deudores(session):
        cliente = session.get(Cliente, deudor.cliente.id)
        if cliente is None:
            continue
        motivo = motivo_para_no_enviar(deudor.saldo, cliente.acepta_whatsapp)
        if motivo is None and cliente.id in ya_enviados:
            motivo = "ya_enviado"
        if motivo is not None:
            if motivo != "al_dia":
                omitidos.append(
                    ClienteOmitido(cliente=deudor.cliente, saldo=deudor.saldo, motivo=motivo)  # type: ignore[arg-type]
                )
            continue
        envio = _enviar(session, whatsapp, cliente, TIPO_QUINCENAL, usuario_id, ahora)
        salida = a_salida(envio, cliente)
        (fallidos if envio.estado_entrega == ENTREGA_FALLIDO else enviados).append(salida)
    session.commit()
    return ResultadoQuincena(
        modo_prueba=whatsapp.modo_prueba, enviados=enviados, fallidos=fallidos, omitidos=omitidos
    )


def ultimo_envio_quincenal(session: Session) -> datetime | None:
    fecha = session.scalar(
        select(func.max(EnvioEstadoCuenta.fecha)).where(EnvioEstadoCuenta.tipo == TIPO_QUINCENAL)
    )
    return _utc(fecha) if fecha else None


def quincena_pendiente(session: Session, ahora: datetime | None = None) -> bool:
    """Inicio del Contador: desde el día de cobro (15 o último del mes) hasta que se haga."""
    ahora = _ahora(ahora)
    ultimo = ultimo_envio_quincenal(session)
    return envio_quincenal_pendiente(
        ahora.date(), ultimo.astimezone(HORA_COLOMBIA).date() if ultimo else None
    )


def clientes_por_enviar(session: Session, ahora: datetime | None = None) -> int:
    """Clientes con saldo que aceptan WhatsApp y aún no reciben el envío de esta quincena."""
    ya = _quincenales_desde(session, _inicio_dia_cobro(_ahora(ahora)))
    total = 0
    for deudor in lista_deudores(session):
        cliente = session.get(Cliente, deudor.cliente.id)
        if cliente is not None and cliente.acepta_whatsapp and cliente.id not in ya:
            total += 1
    return total


def envios_fallidos(session: Session, ahora: datetime | None = None) -> int:
    """Inicio del Administrador: envíos fallidos de los últimos 15 días."""
    desde = _ahora(ahora) - timedelta(days=DIAS_FALLIDOS)
    return int(
        session.scalar(
            select(func.count(EnvioEstadoCuenta.id)).where(
                EnvioEstadoCuenta.estado_entrega == ENTREGA_FALLIDO,
                EnvioEstadoCuenta.fecha >= desde.astimezone(UTC),
            )
        )
        or 0
    )


def resumen(
    session: Session, whatsapp: ProveedorWhatsApp, ahora: datetime | None = None
) -> ResumenEnvios:
    ahora = _ahora(ahora)
    no_aceptan = []
    for deudor in lista_deudores(session):
        cliente = session.get(Cliente, deudor.cliente.id)
        if cliente is not None and not cliente.acepta_whatsapp:
            no_aceptan.append(
                ClienteOmitido(cliente=deudor.cliente, saldo=deudor.saldo, motivo=MOTIVO_NO_ACEPTA)
            )
    filas = session.execute(
        select(EnvioEstadoCuenta, Cliente)
        .join(Cliente, Cliente.id == EnvioEstadoCuenta.cliente_id)
        .order_by(EnvioEstadoCuenta.fecha.desc(), EnvioEstadoCuenta.id.desc())
        .limit(LIMITE_HISTORIAL)
    ).all()
    return ResumenEnvios(
        modo_prueba=whatsapp.modo_prueba,
        dia_de_cobro=ultimo_dia_de_cobro(ahora.date()),
        envio_quincenal_pendiente=quincena_pendiente(session, ahora),
        ultimo_envio_quincenal=ultimo_envio_quincenal(session),
        por_enviar=clientes_por_enviar(session, ahora),
        no_aceptan=no_aceptan,
        envios=[a_salida(envio, cliente) for envio, cliente in filas],
    )


# --- Webhook de Meta --------------------------------------------------------------------------


def registrar_estado_entrega(
    session: Session, message_id: str, estado: str, error: str | None = None
) -> bool:
    """Actualiza el estado de entrega que avisa Meta. False si el mensaje no es nuestro."""
    envio = session.scalar(
        select(EnvioEstadoCuenta).where(EnvioEstadoCuenta.whatsapp_message_id == message_id)
    )
    if envio is None:
        return False
    envio.estado_entrega = nuevo_estado_entrega(envio.estado_entrega, estado)
    if envio.estado_entrega == ENTREGA_FALLIDO and error:
        envio.error = error
    envio.actualizado_en = datetime.now(UTC)
    return True


def ultimo_evento_webhook(session: Session) -> datetime | None:
    fecha = session.scalar(select(func.max(EnvioEstadoCuenta.actualizado_en)))
    return _utc(fecha) if fecha else None


# --- Configuración (solo Administrador) -------------------------------------------------------


def estado_whatsapp(session: Session) -> EstadoWhatsApp:
    c = credenciales.cargar(session)
    f = credenciales.fila(session)
    if c.proveedor == credenciales.ULTRAMSG:
        configurado = bool(c.ultramsg_instance_id and c.ultramsg_token)
    else:
        configurado = bool(c.access_token and c.phone_number_id)
    return EstadoWhatsApp(
        configurado=configurado,
        modo_prueba=c.modo_prueba or not configurado,
        modo_prueba_guardado=bool(f and f.modo_prueba),
        modo_prueba_entorno=get_settings().whatsapp_test_mode,
        phone_number_id=c.phone_number_id,
        business_account_id=c.business_account_id,
        app_id=c.app_id,
        api_version=c.api_version,
        webhook_ruta=WEBHOOK_RUTA,
        token_configurado=bool(c.access_token),
        token_final=c.token_final,
        app_secret_configurado=bool(c.app_secret),
        verify_token_configurado=bool(c.verify_token),
        origen=c.origen,  # type: ignore[arg-type]
        actualizado_en=_utc(f.actualizado_en) if f and f.actualizado_en else None,
        envios_fallidos_15_dias=envios_fallidos(session),
        ultimo_evento_webhook=ultimo_evento_webhook(session),
        proveedor=c.proveedor,  # type: ignore[arg-type]
        proveedor_origen=c.proveedor_origen,  # type: ignore[arg-type]
        ultramsg_instance_id=c.ultramsg_instance_id,
        ultramsg_token_configurado=bool(c.ultramsg_token),
        ultramsg_token_final=c.ultramsg_token_final,
    )


def guardar_conexion(
    session: Session, datos: ConfigWhatsAppNueva, documento_usuario: str
) -> EstadoWhatsApp:
    """Configuración: guarda la conexión que escribe el Administrador (secretos cifrados)."""
    credenciales.guardar(
        session,
        _usuario_id(session, documento_usuario),
        **datos.model_dump(),
    )
    return estado_whatsapp(session)


def lista_plantillas() -> list[PlantillaSalida]:
    return [
        PlantillaSalida(
            nombre=p.nombre,
            cuando=p.cuando,
            categoria=plantillas.CATEGORIA,
            idioma=plantillas.IDIOMA,
            encabezado_documento=p.encabezado_documento,
            cuerpo=p.cuerpo,
            pie=p.pie,
            variables=[
                VariablePlantilla(numero=v.numero, dato=v.dato, ejemplo=v.ejemplo)
                for v in p.variables
            ],
            vista_previa=plantillas.texto_con_valores(p, [v.ejemplo for v in p.variables]),
        )
        for p in plantillas.PLANTILLAS
    ]
