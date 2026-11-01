class AppError(Exception):

    def __init__(self, message: str, field: str | None = None):
        super().__init__(message)
        self.message = message
        self.field = field

    def __str__(self):
        return self.message


class ProductoNoEncontradoError(AppError):
    """Producto no encontrado"""


class StockInsuficienteError(AppError):
    """Stock insuficiente"""


class VentaNoEncontradaError(AppError):
    """Venta no encontrada"""


class UsuarioNoEncontradoError(AppError):
    """Usuario no encontrado"""


class DatosInvalidosError(AppError):
    """Datos de entrada inválidos"""