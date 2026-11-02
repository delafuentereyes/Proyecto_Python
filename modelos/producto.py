from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Producto:
    codigo: str
    nombre: str
    categoria: str
    consola: str
    condicion: str
    precio_bruto: float
    stock: int
    id: Optional[int] = field(default=None)

    CATEGORIAS_PRODUCTOS = (
        "Videojuego",
        "Consola",
        "Accesorio",
        "Figura"
    )
    
    CONSOLAS = (
        "PlayStation", 
        "Nintendo", 
        "XBOX"
    )
    
    CONDICIONES_PRODUCTOS = (
        "Nuevo",
        "Usado"
    )

    def __str__(self) -> str:
        return (
            f"{self.codigo} - {self.nombre} - {self.categoria} - "
            f"{self.consola} - {self.condicion} - "
            f"₡{self.precio_bruto:,.2f} - Stock: {self.stock}"
        )
