from modelos.usuario import Usuario
from repositorios import usuarios_repo
from excepciones import app_excepciones

CONSTANTES_USUARIOS = Usuario

def validar(nombre_completo: str, nombre_usuario: str,
            password: str, rol: str,
            usuario_id: int | None = None):

    nombre_completo = nombre_completo.strip()
    nombre_usuario = nombre_usuario.strip()
    password = password.strip()
    rol = rol.strip()

    if len(nombre_completo) <= 2:
        raise app_excepciones.DatosInvalidosError(
            "El nombre debe tener más de dos caracteres", field="nombre_completo"
        )

    if not nombre_usuario:
        raise app_excepciones.DatosInvalidosError(
            "El nombre de usuario es obligatorio", field="nombre_usuario"
        )

    if rol not in CONSTANTES_USUARIOS.TIPOS_ROLES:
        raise app_excepciones.DatosInvalidosError(
            "El rol seleccionado no es válido", field="rol"
        )

    if not password.strip() or len(password.strip()) < 6:
        raise app_excepciones.DatosInvalidosError(
            "La contraseña debe tener al menos 6 caracteres", field="password"
        )

    for usu in usuarios_repo.leer_todos():
        if nombre_usuario == usu.nombre_usuario and usuario_id != usu.id:
            raise app_excepciones.DatosInvalidosError(
                "Ese nombre de usuario ya existe en el sistema", field="nombre_usuario"
            )
    return (nombre_completo, nombre_usuario, password, rol)

def crear(nombre_completo: str, nombre_usuario: str,
          password: str, rol: str):
    try:
        (nombre_completo, nombre_usuario,
         password, rol) = validar(
            nombre_completo, nombre_usuario,
            password, rol
        )

        usuario = CONSTANTES_USUARIOS(nombre_completo, nombre_usuario, password, rol)

        resultado = usuarios_repo.crear(usuario)
        return resultado
    except app_excepciones.AppError:
        raise
    except Exception as error:
        raise Exception("No se agregó el usuario") from error
    
def modificar(usuario_id: int, nombre_completo: str,
              nombre_usuario: str, password: str, rol: str):
    try:
        (nombre_completo, nombre_usuario,
         password, rol) = validar(
            nombre_completo, nombre_usuario,
            password, rol, usuario_id
        )

        usuario = leer_por_id(usuario_id)
        usuario = CONSTANTES_USUARIOS(nombre_completo, nombre_usuario, password, rol, usuario.id)

        resultado = usuarios_repo.modificar(usuario)
        return resultado
    except:
        raise Exception("No se modificó el usuario")
    
def leer_todos() -> list[Usuario]:
    return usuarios_repo.leer_todos()

def leer_por_id(usuario_id: int) -> Usuario:
    usuario = usuarios_repo.leer_por_id(usuario_id)

    if usuario == None:
        raise app_excepciones.UsuarioNoEncontradoError("Ese usuario no existe")
    return usuario

def leer_por_nombre_usuario(nombre_usuario: str) -> Usuario:
    usuario = usuarios_repo.leer_por_nombre_usuario(nombre_usuario)

    if usuario == None:
        raise app_excepciones.UsuarioNoEncontradoError("Ese usuario no existe")
    return usuario


def autenticar_login(nombre_usuario: str, password: str) -> Usuario:
    nombre_usuario = nombre_usuario.strip()
    password = password.strip()

    usuario = usuarios_repo.leer_por_nombre_usuario(nombre_usuario)

    if usuario is None or usuario.password != password:
        raise app_excepciones.DatosInvalidosError(
            "Nombre de usuario o contraseña incorrectos"
        )
    return usuario

def eliminar(usuario_id: int) -> bool:
    try:
        usuario = leer_por_id(usuario_id)
        resultado = usuarios_repo.eliminar(usuario.id)
        return resultado
    except:
        raise Exception("No se eliminó el usuario")