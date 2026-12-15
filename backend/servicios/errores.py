"""Errores de los servicios. `backend/routers/errores.py` los convierte en respuestas HTTP."""


class ErrorCampo(Exception):
    """Dato inválido que solo se descubre con la base de datos (422 con el campo).

    `ruta`: dónde está el campo dentro del cuerpo, p. ej. `("lineas", 2)` para el tercer producto
    de una compra (HU07). Sin ruta, el campo está en la raíz.
    """

    def __init__(self, campo: str, mensaje: str, ruta: tuple[str | int, ...] = ()):
        super().__init__(mensaje)
        self.campo = campo
        self.mensaje = mensaje
        self.ruta = ruta


class Conflicto(Exception):
    """Registro duplicado, p. ej. un teléfono de cliente que ya existe (409).

    `existente_id`: el registro que ya existe, para que la interfaz lo pueda abrir.
    """

    def __init__(self, campo: str, mensaje: str, existente_id: int | None = None):
        super().__init__(mensaje)
        self.campo = campo
        self.mensaje = mensaje
        self.existente_id = existente_id


class NoEncontrado(Exception):
    """El registro pedido no existe (404)."""


class ErrorAlmacen(Exception):
    """No se pudo guardar o leer una imagen en el almacenamiento (503)."""
