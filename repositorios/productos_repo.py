import sqlite3

from modelos.producto import Producto
from utilidades.conexion import conexion


CONSTANTES_PRODUCTO = Producto

_PREFIJOS_CATEGORIA = {
    "Videojuego": "VJ",
    "Consola": "CON",
    "Accesorio": "ACC",
    "Figura": "FIG"
}

def convert_producto(fila: sqlite3.Row) -> Producto | None:
    """Convertir una fila de la BD en un objeto Producto"""
    if fila is None:
        return None

    return Producto(
        id=fila["id"],
        codigo=fila["codigo"],
        nombre=fila["nombre"],
        categoria=fila["categoria"],
        consola=fila["consola"],
        condicion=fila["condicion"],
        precio_bruto=fila["precio_bruto"],
        stock=fila["stock"]
    )

def crear(prod: Producto) -> Producto:
    """Agregar un producto"""
    with conexion() as con:

        con.execute("""UPDATE contadores_productos
                    SET ultimo_consecutivo = ultimo_consecutivo + 1
                    WHERE categoria = ?""", (prod.categoria,)
                    )

        fila = con.execute("""SELECT ultimo_consecutivo
                           FROM contadores_productos
                           WHERE categoria = ?""", (prod.categoria,)).fetchone()
        if fila is None:
            raise ValueError("No existe un contador para esta categoría")

        prefijo = _PREFIJOS_CATEGORIA[prod.categoria]
        consecutivo = fila["ultimo_consecutivo"]

        prod.codigo = f"{prefijo}-{consecutivo:04d}"

        cursor = con.execute("""INSERT INTO productos 
                             (codigo, nombre, categoria, consola, condicion, precio_bruto, stock)
                             VALUES (?, ?, ?, ?, ?, ?, ?)""",
                             (prod.codigo, prod.nombre, prod.categoria, prod.consola, prod.condicion, prod.precio_bruto,prod.stock)
                             )
        prod.id = cursor.lastrowid
    return prod

def modificar(prod: Producto) -> Producto:
    """Modificar valores de un producto"""
    with conexion() as con:
        con.execute("""UPDATE productos
                    SET codigo = ?, nombre = ?, categoria = ?,
                    consola = ?, condicion = ?, precio_bruto = ?, stock = ?
                    WHERE id = ?""",
                    (prod.codigo, prod.nombre, prod.categoria, prod.consola, prod.condicion, prod.precio_bruto, prod.stock, prod.id)
                    )
    return prod

def eliminar(prod_id: int) -> bool:
    """Eliminar el producto"""
    with conexion() as con:
        cursor = con.execute("DELETE FROM productos WHERE id = ?",
                             (prod_id,)
                             )
    return cursor.rowcount > 0

def leer_todos() -> list[Producto]:
    """Leer todos los productos"""
    with conexion() as con:
        filas = con.execute("SELECT * FROM productos ORDER BY id").fetchall()
    return [convert_producto(fila) for fila in filas]

def generar_stock_bajo():
    """Generar productos con existencias bajas"""
    for p in leer_todos():
        if p.categoria == "Videojuego" and p.stock < 4:
            yield p
        elif p.categoria == "Consola" and p.stock <= 3:
            yield p
        elif p.categoria == "Accesorio" and p.stock <= 3:
            yield p
        elif p.categoria == "Figura" and p.stock <= 2:
            yield p

def leer_por_id(prod_id: int) -> Producto | None:
    """Buscar el producto por ID de la BD"""
    with conexion() as con:
        fila = con.execute("SELECT * FROM productos WHERE id = ?", (prod_id,)).fetchone()
    return convert_producto(fila)

def leer_por_codigo(codigo: str) -> Producto | None:
    """Buscar el producto por código único"""
    with conexion() as con:
        fila = con.execute("SELECT * FROM productos WHERE codigo = ?", (codigo,)).fetchone()
    return convert_producto(fila)
