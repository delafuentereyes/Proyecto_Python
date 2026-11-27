from modelos.usuario import Usuario

_usuario_actual: Usuario | None = None

def iniciar(usuario: Usuario) -> None:
    """Inicio de sesión"""
    global _usuario_actual
    _usuario_actual = usuario

def cerrar() -> None:
    """Cerrar sesión"""
    global _usuario_actual
    _usuario_actual = None

def usuario_actual() -> Usuario | None:
    """Tomar el usuario actual"""
    return _usuario_actual

def es_usuario_actual(usuario_id: int) -> bool:
    """Validar si es el usuario actual"""
    return _usuario_actual is not None and _usuario_actual.id == usuario_id

def es_administrador() -> bool:
    """Validar si el usuario actual es Administrador"""
    return _usuario_actual is not None and _usuario_actual.rol == "Administrador"

def tiene_acceso(seccion: str) -> bool:
    """Si el usuario actual es diferente a Administrador, validar a qué tiene acceso"""
    if _usuario_actual is None:
        return False
    if es_administrador():
        return True
    return seccion in ("productos", "ventas")
