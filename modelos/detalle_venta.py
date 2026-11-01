from dataclasses import dataclass, field
from typing import Optional

from modelos.producto import Producto

@dataclass
class DetalleVenta:
    producto: Producto
    cantidad: int
    precio_unitario: float
    id: Optional[int] = field(default=None)

    def subtotal(self) -> float:
        return self.cantidad * self.precio_unitario

    def __str__(self) -> str:
        return (
            f"{self.producto.nombre} - "
            f"Cantidad: {self.cantidad} - "
            f"Precio unitario: ₡{self.precio_unitario} - "
            f"Subtotal: ₡{self.subtotal()}"
        )