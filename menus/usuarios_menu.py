from servicios import usuarios_servicio
from excepciones import app_excepciones
from console_helpers import helper_pedir

def menu_usuarios():
    while True:
        print("\n===== GESTIÓN DE USUARIOS =====")
        print("1. Registrar usuario")
        print("2. Consultar todos los usuarios")
        print("3. Buscar usuario")
        print("4. Modificar usuario")
        print("5. Eliminar usuario")
        print("0. Volver al menú principal")

        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":
            print("Registrar usuario")
        elif opcion == "2":
            print("Consultar usuarios")
        elif opcion == "3":
            print("Buscar usuario")
        elif opcion == "4":
            print("Modificar usuario")
        elif opcion == "5":
            print("Eliminar usuario")
        elif opcion == "0":
            break
        else:
            print("Opción no válida")