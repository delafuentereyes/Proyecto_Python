# Proyecto_Python
1. Nombre del proyecto: 

    Sistema para Manejo de Inventario y Ventas para Tienda de Videojuegos en Puriscal

2. Descripción del problema: 

    A principios de los años 2000, Puriscal contaba con varias tiendas especializadas en videojuegos, consolas y accesorios. Sin embargo, el crecimiento de las ventas digitales provocó el descenso de estos comercios, hasta que la última tienda de la zona cerró su operación física y virtual alrededor de 2017.

    En 2026 resurge el interés por los videojuegos físicos y las consolas retro, impulsado por la preferencia de los consumidores por conservar sus juegos en formato físico. Esto representa una oportunidad para establecer nuevamente una tienda de videojuegos en Puriscal.

    Ante esta iniciativa, surge la necesidad de implementar un sistema informático que permita administrar las ventas y el inventario de manera ordenada y segura, reduciendo los errores, la pérdida de información y las dificultades que implica llevar estos procesos manualmente.

3. Objetivo del sistema: 

    Desarrollar un sistema para la gestión de inventario y ventas, con el fin de optimizar el control de existencias, agilizar el proceso de comercialización de productos e impulsar la correcta toma de decisiones en la tienda de videojuegos de Puriscal.

4. Principales funcionalidades:

    - Registro, consulta, modificación y eliminación de usuarios con roles de Administrador y Vendedor.
    - Inicio de sesión mediante las credenciales nombre de usuario y contraseña.
    - Registro, consulta, modificación y eliminación de productos.
    - Control de existencias y validación del inventario disponible.
    - Registro de ventas con selección de productos, cantidades, clientes y métodos de pago.
    - Aplicación automática de descuentos según el método de pago.
    - Consulta, modificación y cancelación de ventas.
    - Actualización automática del inventario al registrar, modificar o cancelar ventas.
    - Visualización de facturas con el detalle de los productos y los importes de cada venta.
    - Generación de reportes sobre ventas, ingresos netos, métodos de pago, productos más vendidos y ventas por plataforma de videojuegos.
    - Control de acceso a las funcionalidades según el rol del usuario.
    - Almacenamiento de la información mediante una base de datos.
    - Cifrado de las contraseñas almacenadas en el sistema.

5. Tecnologías utilizadas:

    - Python: Lenguaje de programación utilizado para desarrollar la aplicación.
    - Tkinter: Biblioteca utilizada para construir la interfaz gráfica.
    - SQLite: Sistema de gestión de bases de datos para almacenar la información.
    - Matplotlib: Biblioteca utilizada para generar gráficos en el módulo de reportes.
    - Cryptography (Fernet): Biblioteca utilizada para cifrar las contraseñas.
    - PyInstaller: Herramienta utilizada para empaquetar la aplicación como ejecutable.
    - GitHub: Software para almacenar el código y controlar las versiones.

6. Requisitos para ejecutar el programa: 

    - Sistema operativo: Windows 10 o superior.
    - Python: Versión 3.14 o superior, únicamente si se ejecuta desde el código fuente.
    - Dependencias: Matplotlib y Cryptography, si se ejecuta desde el código fuente.
    - Base de datos: SQLite, incluida en Python mediante sqlite3.
    - Memoria RAM: 4 GB como mínimo recomendado.
    - Almacenamiento: Espacio disponible para la aplicación y sus archivos de datos.

7. Instrucciones de instalación:

    Desde el archivo ejecutable (.exe)
        - Descargar o copiar la carpeta TiendaVideojuegos en el equipo.
        - Verificar que los archivos del programa se encuentren dentro de la carpeta.

    Desde el código fuente
        - Instalar Python 3.14 o superior.
        - Descargar o clonar el repositorio del proyecto.
        - Abrir una terminal en la carpeta principal del proyecto.
        - Instalar las dependencias necesarias:
            `pip install matplotlib cryptography`

8. Instrucciones de ejecución:

    Desde el archivo ejecutable (.exe)
        - Abrir la carpeta TiendaVideojuegos.
        - Ejecutar el archivo TiendaVideojuegos.exe.
        - El sistema creará automáticamente la carpeta de almacenamiento de datos en %LOCALAPPDATA%\TiendaVideojuegos durante el primer inicio.
        - Iniciar sesión con las credenciales correspondientes.

    Desde el código fuente
        - Abrir una terminal en la carpeta principal del proyecto.
        - Ejecutar el siguiente comando:
            `python main.py`
        - Iniciar sesión con las credenciales correspondientes.

9. Credenciales de prueba:

    Administrador
        Usuario: chuz_admin
        Contraseña: contra123
    
    Vendedor:
        Usuario: diego_user
        Contraseña: contra123

10. Estructura general del proyecto:

    Proyecto_Python/
    │
    ├── excepciones/
    │   └── app_excepciones.py
    │
    ├── menus/
    │   ├── consola/
    │   │   ├── productos_menu.py
    │   │   ├── usuarios_menu.py
    │   │   └── ventas_menu.py
    │   │
    │   └── ui/
    │       ├── elementos_visuales.py
    │       ├── pantalla_factura.py
    │       ├── pantalla_home.py
    │       ├── pantalla_login.py
    │       ├── pantalla_productos.py
    │       ├── pantalla_reportes.py
    │       ├── pantalla_usuarios.py
    │       └── pantalla_ventas.py
    │
    ├── modelos/
    │   ├── detalle_venta.py
    │   ├── producto.py
    │   ├── usuario.py
    │   └── venta.py
    │
    ├── repositorios/
    │   ├── productos_repo.py
    │   ├── usuarios_repo.py
    │   └── ventas_repo.py
    │
    ├── servicios/
    │   ├── productos_servicio.py
    │   ├── reportes_servicio.py
    │   ├── usuarios_servicio.py
    │   └── ventas_servicio.py
    │
    ├── utilidades/
    │   ├── conexion.py
    │   ├── empaquetado.py
    │   ├── encriptaciones.py
    │   └── sesion_usuario.py
    │
    ├── clave.key
    ├── database.sqlite3
    ├── main.py
    └── README.md
