import sqlite3

from modelos.usuario import Usuario
from utilidades.conexion import conexion
from utilidades.encriptaciones import encriptar, desencriptar, esta_encriptado

def _password_en_claro(valor: str) -> str:
    """Descifrar la contraseña si está cifrada."""
    return desencriptar(valor) if esta_encriptado(valor) else valor

def convert_usuario(fila: sqlite3.Row) -> Usuario | None:
    """Convertir una fila de la BD en un objeto Usuario"""
    if fila is None:
        return None

    return Usuario(
        id=fila["id"],
        nombre_completo=fila["nombre_completo"],
        nombre_usuario=fila["nombre_usuario"],
        password=_password_en_claro(fila["password"]),
        rol=fila["rol"]
    )

def crear(usu: Usuario) -> Usuario:
    """Agregar un usuario"""
    with conexion() as con:
        cursor = con.execute("""INSERT INTO usuarios (nombre_completo, nombre_usuario, password, rol)
                             VALUES (?, ?, ?, ?)""",
                             (usu.nombre_completo, usu.nombre_usuario, encriptar(usu.password), usu.rol)
                             )
        usu.id = cursor.lastrowid
    return usu

def modificar(usu: Usuario) -> Usuario:
    """Modificar los valores de un usuario"""
    with conexion() as con:
        con.execute("""UPDATE usuarios SET nombre_completo = ?, nombre_usuario = ?, password = ?, rol = ?
                    WHERE id = ?""",
                    (usu.nombre_completo, usu.nombre_usuario, encriptar(usu.password), usu.rol, usu.id)
                    )
    return usu

def eliminar(usu_id: int) -> bool:
    """Eliminar un usuario"""
    with conexion() as con:
        cursor = con.execute("DELETE FROM usuarios WHERE id = ?", (usu_id,))
    return cursor.rowcount > 0

def leer_todos() -> list[Usuario]:
    """Consultar todos los usuarios"""
    with conexion() as con:
        filas = con.execute("SELECT * FROM usuarios ORDER BY id").fetchall()
    return [convert_usuario(fila) for fila in filas]

def leer_por_id(usu_id: int) -> Usuario | None:
    """Buscar un usuario por ID de la BD"""
    with conexion() as con:
        fila = con.execute("SELECT * FROM usuarios WHERE id = ?", (usu_id,)).fetchone()
    return convert_usuario(fila)

def leer_por_nombre_usuario(nombre_usuario: str) -> Usuario | None:
    """Buscar un usuario por nombre de usuario del sistema"""
    with conexion() as con:
        fila = con.execute("SELECT * FROM usuarios WHERE nombre_usuario = ?", (nombre_usuario,)).fetchone()
    return convert_usuario(fila)