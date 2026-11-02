from modelos.producto import Producto

CONSTANTES_PRODUCTO = Producto
productos: list[Producto] = []
_ultimo_id_ = 0

_ultimos_codigos = {
    "Videojuego": 0,
    "Consola": 0,
    "Accesorio": 0,
    "Figura": 0
}

_PREFIJOS_CATEGORIA = {
    "Videojuego": "VJ",
    "Consola": "CON",
    "Accesorio": "ACC",
    "Figura": "FIG"
}

def crear(prod: Producto) -> Producto:
    """Agregar un producto"""
    global _ultimo_id_

    _ultimo_id_ += 1
    _ultimos_codigos[prod.categoria] += 1

    prefijo = _PREFIJOS_CATEGORIA[prod.categoria]
    consecutivo = _ultimos_codigos[prod.categoria]

    prod.id = _ultimo_id_
    prod.codigo = f"{prefijo}-{consecutivo:04d}"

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

def generar_stock_bajo():
    """Generar productos con existencias bajas"""
    for p in productos:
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