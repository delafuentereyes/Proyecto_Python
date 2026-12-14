from servicios import usuarios_servicio
from excepciones import app_excepciones
from utilidades.console_helpers import helper_pedir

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
            registrar_usuario()
        elif opcion == "2":
            consultar_usuarios()
        elif opcion == "3":
            buscar_usuario()
        elif opcion == "4":
            modificar_usuario()
        elif opcion == "5":
            eliminar_usuario()
        elif opcion == "0":
            break
        else:
            print("Opción no válida")
            
def registrar_usuario():
    print("\n===== REGISTRAR USUARIO =====")

    nombre_completo = input("Nombre completo: ")
    nombre_usuario = input("Nombre de usuario: ")
    password = input("Contraseña: ")

    print("\nRoles disponibles:")
    for rol in usuarios_servicio.CONSTANTES_USUARIOS.TIPOS_ROLES:
        print(f"- {rol}")

    rol = input("Rol: ")

    try:
        usuario = usuarios_servicio.crear(nombre_completo, nombre_usuario,
                                          password, rol)

        print("\n¡Usuario registrado correctamente!")
        print(usuario)

    except app_excepciones.AppError as error:
        print(f"\nError: {error}")
    except Exception as error:
        print(f"\nOcurrió un error inesperado: {error}")
        
def consultar_usuarios():
    print("\n===== LISTADO DE USUARIOS =====")

    usuarios = usuarios_servicio.leer_todos()

    if not usuarios:
        print("No hay usuarios registrados.")
        return

    for usuario in usuarios:
        print(usuario)
        
def buscar_usuario():
    print("\n===== BUSCAR USUARIO =====")

    nombre_usuario = input("Nombre de usuario: ")

    try:
        usuario = usuarios_servicio.leer_por_nombre_usuario(nombre_usuario)
        print("\nUsuario encontrado:")
        print(usuario)

    except app_excepciones.UsuarioNoEncontradoError as error:
        print(f"\nError: {error}")
    except Exception as error:
        print(f"\nOcurrió un error inesperado: {error}")
        
def modificar_usuario():
    print("\n===== MODIFICAR USUARIO =====")

    usuarios = usuarios_servicio.leer_todos()
    
    print("\nUsuarios en el sistema:")
    for usuario in usuarios:
        print(f"{usuario.nombre_usuario} - {usuario.nombre_completo}")
        
    nombre_usuario = input("\nIngrese el nombre de usuario: ")

    try:
        usuario = usuarios_servicio.leer_por_nombre_usuario(nombre_usuario)

        print("\nUsuario seleccionado:")
        print(usuario)

        print("\nIngrese los nuevos datos.")
        print("Presione ENTER para conservar el valor actual.\n")

        nombre_completo = helper_pedir("Nombre completo", usuario.nombre_completo)

        nuevo_nombre_usuario = helper_pedir("Nombre de usuario", usuario.nombre_usuario)

        password = helper_pedir("Contraseña", usuario.password)

        print("\nRoles disponibles:")
        for rol in usuarios_servicio.CONSTANTES_USUARIOS.TIPOS_ROLES:
            print(f"- {rol}")

        rol = helper_pedir("Rol", usuario.rol)

        resultado = usuarios_servicio.modificar(
            usuario.id,
            nombre_completo,
            nuevo_nombre_usuario,
            password,
            rol
        )

        print("\n¡Usuario modificado correctamente!")
        print(resultado)
        
    except app_excepciones.AppError as error:
        print(f"\nError: {error}")
    except Exception as error:
        print(f"\nOcurrió un error inesperado: {error}")
        
def eliminar_usuario():
    print("\n===== ELIMINAR USUARIO =====")
    
    usuarios = usuarios_servicio.leer_todos()
    print("\nUsuarios en el sistema:")
    for usuario in usuarios:
        print(f"{usuario.nombre_usuario} - {usuario.nombre_completo}")
        
    nombre_usuario = input("Ingrese el nombre de usuario: ")

    try:
        usuario = usuarios_servicio.leer_por_nombre_usuario(nombre_usuario)

        print("\nUsuario seleccionado:")
        print(usuario)

        confirmacion = input("\n¿Está seguro de que desea eliminar este usuario? (S/N): ").strip().upper()

        if confirmacion == "S":
            resultado = usuarios_servicio.eliminar(usuario.id)

            if resultado:
                print("\n¡Usuario eliminado correctamente!")
            else:
                print("\nNo se pudo eliminar el usuario.")

        else:
            print("\nEliminación cancelada.")

    except app_excepciones.AppError as error:
        print(f"\nError: {error}")
    except Exception as error:
        print(f"\nOcurrió un error inesperado: {error}")