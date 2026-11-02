from menus import productos_menu, usuarios_menu, ventas_menu

def menu_principal():
    while True:
        print("\n===== SISTEMA DE TIENDA DE VIDEOJUEGOS =====")
        print("1. Gestión de productos")
        print("2. Gestión de usuarios")
        print("3. Gestión de ventas")
        print("4. Reportes")
        print("0. Salir")

        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":
            productos_menu.menu_productos()
        elif opcion == "2":
            usuarios_menu.menu_usuarios()
        elif opcion == "3":
            ventas_menu.menu_ventas()
        elif opcion == "4":
            print("PENDIENTE")
        elif opcion == "0":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida")

if __name__ == "__main__":
    menu_principal()