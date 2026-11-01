from repositorios import productos_repo
from modelos.producto import Producto
from excepciones import app_excepciones

CONSTANTES_PRODUCTOS = Producto

def validar(codigo: str, nombre: str, 
            categoria: str, consola: str,
            condicion: str, precio_bruto: str,
            stock: str, producto_id: int | None = None):

    codigo = codigo.strip().upper()
    nombre = nombre.strip()
    categoria = categoria.strip().title()
    consola = consola.strip()
    condicion = condicion.strip().capitalize()

    try:
        precio_bruto = float(precio_bruto)
        stock = int(stock)
    except ValueError:
        raise app_excepciones.DatosInvalidosError("El precio debe ser numérico y el stock debe ser un número entero")

    if not codigo:
        raise app_excepciones.DatosInvalidosError("El código del producto es obligatorio", field="codigo")

    if not nombre:
        raise app_excepciones.DatosInvalidosError("El nombre del producto es obligatorio", field="nombre")

    if categoria not in CONSTANTES_PRODUCTOS.CATEGORIAS_PRODUCTOS:
        raise app_excepciones.DatosInvalidosError("La categoría seleccionada no es válida", field="categoria")

    if consola not in CONSTANTES_PRODUCTOS.CONSOLAS:
        raise app_excepciones.DatosInvalidosError("La consola seleccionada no es válida", field="consola")

    if condicion not in CONSTANTES_PRODUCTOS.CONDICIONES_PRODUCTOS:
        raise app_excepciones.DatosInvalidosError("La condición seleccionada no es válida", field="condicion")

    if precio_bruto <= 0:
        raise app_excepciones.DatosInvalidosError("El precio debe ser mayor que cero", field="precio_bruto")

    if stock < 0:
        raise app_excepciones.DatosInvalidosError("El stock no puede ser negativo", field="stock")

    for prod in productos_repo.leer_todos():
        if codigo == prod.codigo and producto_id != prod.id:
            raise app_excepciones.DatosInvalidosError(
                f"Ya existe un producto con ese código: {prod.codigo} - {prod.nombre}", field="codigo"
            )
    return (codigo, nombre, categoria, consola, condicion, precio_bruto, stock)

def crear(codigo: str, nombre: str,
          categoria: str, consola: str,
          condicion: str, precio_bruto: str, stock: str):
    try:
        (codigo, nombre, categoria, consola, condicion, 
         precio_bruto, stock) = validar(codigo, nombre,
                                        categoria, consola,
                                        condicion, precio_bruto, 
                                        stock)

        producto = CONSTANTES_PRODUCTOS(codigo, nombre, categoria, consola, 
                                        condicion, precio_bruto, stock)

        resultado = productos_repo.crear(producto)
        return resultado
    except Exception:
        raise Exception("No se creó el producto")
    
def modificar(producto_id: int, codigo: str, nombre: str, categoria: str,
              consola: str, condicion: str, precio_bruto: str, stock: str):
    try:
        (codigo, nombre, categoria, consola, 
         condicion, precio_bruto, stock) = validar(codigo, nombre, categoria,
                                                   consola, condicion, precio_bruto,
                                                   stock, producto_id)

        producto = leer_por_id(producto_id)
        producto = CONSTANTES_PRODUCTOS(codigo, nombre, categoria, consola, 
                                        condicion, precio_bruto, stock, producto.id)
        resultado = productos_repo.modificar(producto)
        return resultado
    except Exception:
        raise Exception("No se modificó el producto")
    
def leer_todos() -> list[Producto]:
    return productos_repo.leer_todos()

def leer_por_id(producto_id: int) -> Producto:
    producto = productos_repo.leer_por_id(producto_id)

    if producto == None:
        raise app_excepciones.ProductoNoEncontradoError("Ese producto no existe")
    return producto

def leer_por_codigo(codigo: str) -> Producto:
    producto = productos_repo.leer_por_codigo(codigo)

    if producto == None:
        raise app_excepciones.ProductoNoEncontradoError("Ese producto no existe")
    return producto

def eliminar(producto_id: int) -> bool:
    try:
        producto = leer_por_id(producto_id)

        resultado = productos_repo.eliminar(producto.id)
        return resultado
    except Exception:
        raise Exception("No se eliminó el producto")