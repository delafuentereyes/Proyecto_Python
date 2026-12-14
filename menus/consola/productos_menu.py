from servicios import productos_servicio
from excepciones import app_excepciones
from utilidades.console_helpers import helper_pedir

def menu_productos():
    while True:
        print("\n===== GESTIÓN DE PRODUCTOS =====")
        print("1. Registrar producto")
        print("2. Consultar todos los productos")
        print("3. Buscar producto por código")
        print("4. Modificar producto")
        print("5. Eliminar producto")
        print("0. Volver al menú principal")

        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":
            registrar_producto()
        elif opcion == "2":
            consultar_productos()
        elif opcion == "3":
            buscar_producto_por_codigo()
        elif opcion == "4":
            modificar_producto()
        elif opcion == "5":
            eliminar_producto()
        elif opcion == "0":
            break
        else:
            print("Opción no válida")

def registrar_producto():
    print("\n===== REGISTRAR PRODUCTO =====")

    nombre = input("Nombre: ")

    print("\nCategorías disponibles:")
    for categoria in productos_servicio.CONSTANTES_PRODUCTOS.CATEGORIAS_PRODUCTOS:
        print(f"- {categoria}")
    categoria = input("Categoría: ")

    print("\nConsolas disponibles:")
    for consola in productos_servicio.CONSTANTES_PRODUCTOS.CONSOLAS:
        print(f"- {consola}")
    consola = input("Consola: ")

    print("\nCondiciones disponibles:")
    for condicion in productos_servicio.CONSTANTES_PRODUCTOS.CONDICIONES_PRODUCTOS:
        print(f"- {condicion}")
    condicion = input("Condición: ")

    precio_bruto = input("Precio bruto: ")
    stock = input("Stock inicial: ")

    try:
        producto = productos_servicio.crear(nombre, categoria, consola, condicion, precio_bruto, stock)
        
        print("\n¡Producto registrado correctamente!")
        print(producto)
    except app_excepciones.AppError as error:
        print(f"\nError: {error}")
    except Exception as error:
        print(f"\nOcurrió un error inesperado: {error}")

def consultar_productos():
    print("\n===== INVENTARIO DE PRODUCTOS =====")

    productos = productos_servicio.leer_todos()

    if not productos:
        print("No hay productos registrados.")
        return

    for producto in productos:
        print(producto)

def buscar_producto_por_codigo():
    print("\n===== BUSCAR PRODUCTO =====")

    productos = productos_servicio.leer_todos()
    print("\nProductos presentes en el sistema:")
    for producto in productos:
        print(f"{producto.codigo} - {producto.nombre}")

    print("\nIngrese el código completo del producto que desea consultar.")
    codigo = input("Código: ")

    try:
        producto = productos_servicio.leer_por_codigo(codigo)

        print("\nProducto encontrado:")
        print(producto)
    except app_excepciones.ProductoNoEncontradoError as error:
        print(f"\nError: {error}")
        
def modificar_producto():
    print("\n===== MODIFICAR PRODUCTO =====")

    productos = productos_servicio.leer_todos()
    print("\nProductos en el sistema:")
    for producto in productos:
        print(f"{producto.codigo} - {producto.nombre}")

    codigo = input("\nIngrese el código del producto: ")

    try:
        producto = productos_servicio.leer_por_codigo(codigo)

        print("\nProducto seleccionado:")
        print(producto)

        print("\nIngrese los nuevos datos del producto.")
        print("Presione ENTER para conservar el valor actual si así lo desea.\n")

        nombre = helper_pedir("Nombre", producto.nombre)

        print("\nCategorías disponibles:")
        for categoria in productos_servicio.CONSTANTES_PRODUCTOS.CATEGORIAS_PRODUCTOS:
            print(f"- {categoria}")
        categoria = helper_pedir("Categoría", producto.categoria)

        print("\nConsolas disponibles:")
        for consola in productos_servicio.CONSTANTES_PRODUCTOS.CONSOLAS:
            print(f"- {consola}")
        consola = helper_pedir("Consola", producto.consola)

        print("\nCondiciones disponibles:")
        for condicion in productos_servicio.CONSTANTES_PRODUCTOS.CONDICIONES_PRODUCTOS:
            print(f"- {condicion}")
        condicion = helper_pedir("Condición", producto.condicion)

        precio_bruto = helper_pedir("Precio bruto", str(producto.precio_bruto))
        stock = helper_pedir("Stock", str(producto.stock))

        resultado = productos_servicio.modificar(producto.id, nombre, categoria, 
                                                 consola, condicion, precio_bruto, stock)

        print("\n¡Producto modificado correctamente!")
        print(resultado)
    except app_excepciones.AppError as error:
        print(f"\nError: {error}")
    except Exception as error:
        print(f"\nOcurrió un error inesperado: {error}")
        
def eliminar_producto():
    print("\n===== ELIMINAR PRODUCTO =====")
    
    productos = productos_servicio.leer_todos()
    print("\nProductos en el sistema:")
    for producto in productos:
        print(f"{producto.codigo} - {producto.nombre}")
    
    codigo = input("\nIngrese el código del producto: ")

    try:
        producto = productos_servicio.leer_por_codigo(codigo)

        print("\nProducto seleccionado:")
        print(producto)

        confirmacion = input("\n¿Está seguro de que desea eliminar este producto? (S/N): ").strip().upper()

        if confirmacion == "S":
            resultado = productos_servicio.eliminar(producto.id)

            if resultado:
                print("\n¡Producto eliminado correctamente!")
            else:
                print("\nNo se pudo eliminar el producto.")
        else:
            print("\nEliminación cancelada.")

    except app_excepciones.AppError as error:
        print(f"\nError: {error}")
    except Exception as error:
        print(f"\nOcurrió un error inesperado: {error}")