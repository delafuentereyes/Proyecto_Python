from modelos import detalle_venta
from servicios import ventas_servicio, productos_servicio, usuarios_servicio
from excepciones import app_excepciones
from utilidades.console_helpers import helper_pedir

def menu_ventas():
    while True:
        print("\n===== GESTIÓN DE VENTAS =====")
        print("1. Registrar venta")
        print("2. Consultar todas las ventas")
        print("3. Buscar venta")
        print("4. Modificar venta")
        print("5. Cancelar venta")
        print("0. Volver al menú principal")

        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":
            registrar_venta()
        elif opcion == "2":
            consultar_ventas()
        elif opcion == "3":
            buscar_venta()
        elif opcion == "4":
            modificar_venta()
        elif opcion == "5":
            cancelar_venta()
        elif opcion == "0":
            break
        else:
            print("Opción no válida")

def registrar_venta():
    print("\n===== REGISTRAR VENTA =====")

    nombre_cliente = input("Nombre del cliente: ")
    nombre_usuario = input("Nombre de usuario del vendedor: ")

    try:
        usuario = usuarios_servicio.leer_por_nombre_usuario(nombre_usuario)

        detalles = []

        productos = productos_servicio.leer_todos()

        print("\n===== PRODUCTOS DISPONIBLES =====")
        print(f"{'Código':<12} {'Nombre':<25} {'Stock'}")

        for producto in productos:
            if producto.stock > 0:
                print(
                    f"{producto.codigo:<12} "
                    f"{producto.nombre:<25} "
                    f"{producto.stock}"
                )

        while True:
            codigo = input("\nCódigo del producto (ENTER para finalizar): ").strip()

            if not codigo:
                break

            producto = productos_servicio.leer_por_codigo(codigo)

            cantidad = int(input("Cantidad: "))

            detalle = detalle_venta.DetalleVenta(producto, cantidad, producto.precio_bruto)

            detalles.append(detalle)

            print("Producto agregado correctamente.")

        print("\nMétodos de pago disponibles:")
        for metodo in ventas_servicio.CONSTANTES_VENTAS.METODOS_PAGO:
            print(f"- {metodo}")

        metodo_pago = input("Método de pago: ")

        venta = ventas_servicio.crear(nombre_cliente, detalles, metodo_pago, usuario.id)

        print("\n¡Venta registrada correctamente!")
        print(venta)

    except ValueError:
        print("\nError: debe ingresar un número válido.")
    except app_excepciones.AppError as error:
        print(f"\nError: {error}")
    except Exception as error:
        print(f"\nOcurrió un error inesperado: {error}")

def consultar_ventas():
    print("\n===== HISTORIAL DE VENTAS =====")

    ventas = ventas_servicio.leer_todos()

    if not ventas:
        print("No hay ventas registradas.")
        return

    for venta in ventas:
        print(venta)
        print("-" * 60)
        
def buscar_venta():
    print("\n===== BUSCAR VENTA =====")

    ventas = ventas_servicio.leer_todos()

    if not ventas:
        print("No hay ventas registradas.")
        return

    print("\n===== FACTURAS REGISTRADAS =====")
    print(f"{'Factura':<15} {'Cliente':<25} {'Vendedor'}")

    for venta in ventas:
        print(
            f"{venta.numero_factura:<15} "
            f"{venta.nombre_cliente:<25} "
            f"{venta.usuario.nombre_usuario}"
        )

    numero_factura = input("\nIngrese el número de factura: ")

    try:
        venta = ventas_servicio.leer_por_numero_factura(numero_factura)

        print("\nVenta encontrada:")
        print(venta)
        print(f"Estado: {venta.estado}")
        
    except app_excepciones.VentaNoEncontradaError as error:
        print(f"\nError: {error}")
    except Exception as error:
        print(f"\nOcurrió un error inesperado: {error}")
        
def modificar_venta():
    print("\n===== MODIFICAR VENTA =====")

    ventas = ventas_servicio.leer_todos()

    if not ventas:
        print("No hay ventas registradas.")
        return

    print("\n===== FACTURAS REGISTRADAS =====")
    print(f"{'Factura':<15} {'Cliente':<25} {'Vendedor'}")

    for venta in ventas:
        print(
            f"{venta.numero_factura:<15} "
            f"{venta.nombre_cliente:<25} "
            f"{venta.usuario.nombre_usuario}"
        )

    numero_factura = input("\nIngrese el número de factura: ")

    try:
        venta = ventas_servicio.leer_por_numero_factura(numero_factura)

        print("\nVenta seleccionada:")
        print(venta)

        print("\nIngrese los nuevos datos. \n")

        nombre_cliente = helper_pedir("Nombre del cliente", venta.nombre_cliente)

        # Copiar los detalles originales
        detalles = [detalle_venta.DetalleVenta(detalle.producto, detalle.cantidad, detalle.precio_unitario) 
                    for detalle in venta.detalles]

        print("\n===== PRODUCTOS DE LA VENTA =====")

        for detalle in detalles:
            print(
                f"{detalle.producto.codigo} - "
                f"{detalle.producto.nombre} - "
                f"Cantidad: {detalle.cantidad}"
            )

            cantidad = helper_pedir("Nueva cantidad",str(detalle.cantidad))
            cantidad = int(cantidad)

            if cantidad == 0:
                detalles.remove(detalle)
            else:
                detalle.cantidad = cantidad

        # Agregar productos nuevos
        while True:
            agregar = input("\n¿Desea agregar otro producto? (S/N): ").strip().upper()

            if agregar != "S":
                break

            print("\n===== PRODUCTOS DISPONIBLES =====")

            for producto in productos_servicio.leer_todos():
                if producto.stock > 0:
                    print(
                        f"{producto.codigo} - "
                        f"{producto.nombre} - "
                        f"Stock: {producto.stock}"
                    )

            codigo = input("\nCódigo del producto: ").strip()
            producto = productos_servicio.leer_por_codigo(codigo)

            if any(detalle.producto.id == producto.id for detalle in detalles):
                print("Este producto ya está en la venta.")
                continue

            cantidad = int(input("Cantidad: "))

            detalles.append(detalle_venta.DetalleVenta(producto, cantidad, producto.precio_bruto))

        if not detalles:
            print("\nLa venta debe contener al menos un producto.")
            return

        print("\nMétodos de pago disponibles:")
        for metodo in ventas_servicio.CONSTANTES_VENTAS.METODOS_PAGO:
            print(f"- {metodo}")
        metodo_pago = helper_pedir("Método de pago", venta.metodo_pago)

        resultado = ventas_servicio.modificar(venta.id, nombre_cliente, detalles, metodo_pago)

        print("\n¡Venta modificada correctamente!")
        print(resultado)

    except ValueError:
        print("\nError: debe ingresar un número válido.")
    except app_excepciones.AppError as error:
        print(f"\nError: {error}")
    except Exception as error:
        print(f"\nOcurrió un error inesperado: {error}")

def cancelar_venta():
    print("\n===== CANCELAR VENTA =====")

    ventas = ventas_servicio.leer_todos()

    if not ventas:
        print("No hay ventas registradas.")
        return

    print("\n===== FACTURAS REGISTRADAS =====")
    print(f"{'Factura':<15} {'Cliente':<25} {'Vendedor'}")

    for venta in ventas:
        print(
            f"{venta.numero_factura:<15} "
            f"{venta.nombre_cliente:<25} "
            f"{venta.usuario.nombre_usuario}"
        )

    numero_factura = input("\nIngrese el número de factura: ")

    try:
        venta = ventas_servicio.leer_por_numero_factura(numero_factura)

        print("\nVenta seleccionada:")
        print(venta)
        print(f"Estado: {venta.estado}")

        confirmar = input("\n¿Está seguro de cancelar esta venta? (S/N): ").strip().upper()

        if confirmar != "S":
            print("\nCancelación anulada.")
            return

        resultado = ventas_servicio.eliminar(venta.id)

        if resultado:
            print("\n¡Venta cancelada correctamente!")
        else:
            print("\nNo se pudo cancelar la venta.")

    except app_excepciones.AppError as error:
        print(f"\nError: {error}")
    except Exception as error:
        print(f"\nOcurrió un error inesperado: {error}")