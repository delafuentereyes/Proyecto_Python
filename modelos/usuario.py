from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Usuario:
    nombre_completo: str
    nombre_usuario: str
    password: str
    rol: str
    id: Optional[int] = field(default=None)

    TIPOS_ROLES = (
        "Administrador", 
        "Vendedor"
    )

    def __str__(self) -> str:
        return (
            f"{self.id} - {self.nombre_completo} - "
            f"{self.nombre_usuario} - {self.rol}"
        )
