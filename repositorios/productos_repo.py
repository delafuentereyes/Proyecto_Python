from modelos.producto import Producto

CONSTANTES_PRODUCTO = Producto
productos: list[Producto] = []
_ultimo_id_ = 0

def crear(prod: Producto) -> Producto:
    """Agregar un producto"""
    global _ultimo_id_
    _ultimo_id_ += 1

    prod.id = _ultimo_id_
    productos.append(prod)
    return prod

def modificar(prod: Producto) -> Producto:
    """Modificar valores de un producto"""
    for p in productos:
        if prod.id == p.id:
            p.codigo = prod.codigo
            p.nombre = prod.nombre
            p.categoria = prod.categoria
            p.consola = prod.consola
            p.condicion = prod.condicion
            p.precio_bruto = prod.precio_bruto
            p.stock = prod.stock
            break
    return prod

def eliminar(prod_id: int) -> bool:
    """Eliminar el producto"""
    eliminado = False
    for p in productos:
        if prod_id == p.id:
            productos.remove(p)
            eliminado = True
            break
    return eliminado

def leer_todos() -> list[Producto]:
    return productos

def leer_por_id(prod_id: int) -> Producto | None:
    """Buscar el producto por ID de la BD"""
    producto = None
    for p in productos:
        if prod_id == p.id:
            producto = p
            break
    return producto

def leer_por_codigo(codigo: str) -> Producto | None:
    """Buscar el producto por código único"""
    producto = None
    for p in productos:
        if codigo == p.codigo:
            producto = p
            break
    return producto