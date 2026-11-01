from modelos.usuario import Usuario

CONSTANTES_USUARIO = Usuario
usuarios: list[Usuario] = []
_ultimo_id_ = 0

def crear(usu: Usuario) -> Usuario:
    """Agregar un usuario"""
    global _ultimo_id_
    _ultimo_id_ += 1

    usu.id = _ultimo_id_
    usuarios.append(usu)
    return usu

def modificar(usu: Usuario) -> Usuario:
    """Modificar los valores de un usuario"""
    for u in usuarios:
        if usu.id == u.id:
            u.nombre_completo = usu.nombre_completo
            u.nombre_usuario = usu.nombre_usuario
            u.password = usu.password
            u.tipo_usuario = usu.tipo_usuario
            break
    return usu

def eliminar(usu_id: int) -> bool:
    """Eliminar un usuario"""
    eliminado = False
    for u in usuarios:
        if usu_id == u.id:
            usuarios.remove(u)
            eliminado = True
            break
    return eliminado

def leer_todos() -> list[Usuario]:
    """Consultar todos los usuarios"""
    return usuarios

def leer_por_id(usu_id: int) -> Usuario:
    """Buscar un usuario por ID de la BD"""
    usuario: Usuario
    for u in usuarios:
        if usu_id == u.id:
            usuario = u
            break
    return usuario

def leer_por_nombre_usuario(nombre_usuario: str) -> Usuario:
    """Buscar un usuario por nombre de usuario del sistema"""
    usuario: Usuario
    for u in usuarios:
        if nombre_usuario == u.nombre_usuario:
            usuario = u
            break
    return usuario