from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

from detalle_venta import DetalleVenta
from usuario import Usuario

@dataclass
class Venta:
    numero_factura: str
    nombre_cliente: str
    fecha: datetime
    detalles: list[DetalleVenta]
    estado: str = "Activa"
    metodo_pago: str
    descuento: float
    usuario: Usuario
    id: Optional[int] = field(default=None)
    
    ESTADOS_VENTAS = (
        "Activa",
        "Cancelada"
    )
    
    METODOS_PAGO = (
        "Efectivo",
        "Tarjeta",
        "SINPE"
    )

    def subtotal(self) -> float:
        return sum(detalle.subtotal() for detalle in self.detalles)

    def total(self) -> float:
        return self.subtotal() - self.descuento

    def __str__(self) -> str:
        return (
            f"Factura: {self.numero_factura} - "
            f"Cliente: {self.nombre_cliente} - "
            f"Fecha: {self.fecha} - "
            f"Método de pago: {self.metodo_pago} - "
            f"Total: ₡{self.total()}"
        )