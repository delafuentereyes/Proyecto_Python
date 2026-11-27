# Proyecto_Python
1. Nombre del proyecto: Sistema para Manejo de Inventario y Ventas para Tienda de Videojuegos en Puriscal

2. Descripción breve: En la versión actual del sistema, se permite realizar acciones CRUD para los usuarios, productos y las ventas del negocio.

3. Cómo ejecutar el proyecto: Se ejecuta desde el archivo 'main.py'

4. Estructura general del proyecto:

Proyecto_Python/
├── main.py             # Donde se ejecuta el sistema
├── database.sqlite3    # Donde se almacenan los datos del sistema
├── console_helpers.py  # Almacena el código necesario para que el usuario pueda dejar sin modificar los datos que no desea modificar.
├── menus/              # Carpeta que almacena los menús o las "vistas" de productos, usuarios y ventas.
├── modelos/            # Carpeta que almacena los modelos de producto, usuario, venta y detalle de venta.
├── repositorios/       # Almacena los repositorios de usuarios, ventas y productos.
├── servicios/          # Almacena los servicios de usuarios, ventas y productos.
├── utilidades/         # Almacena las utilidades del sistema como la conexión la base de datos y la sesión activa del usuario en el sistema.
└── excepciones/        # Almacena las excepciones globales que se utilizan en varios segmentos del sistema.

5. Dependencias necesarias: Se depende de:
- Python como lenguaje de programación
- Tkinter como biblioteca para la interfaz gráfica 
- SQLite3 como motor de base de datos.

6. Funcionalidades implementadas:
- Conexión con la base de datos.
- Inicio de sesión.
- Pantalla principal, usuarios y productos.
- Nav var que se llama en todas las pantallas el cual contiene acceso directo a las distintas pantallas y un cierre de sesión.
- Validación de roles e impacto real dentro del sistema según el mismo.
- CRUD de usuarios.
- Lectura por código en productos mediante coincidencia y lectura de todos.
- Pantalla formulario de usuarios para editar o agregar.
- Ventana de confirmación para eliminar usuario.

7. Funcionalidades pendientes:
- Implementación de los formularios para agregar, editar y eliminar productos desde la interfaz gráfica.
- Desarrollo de la interfaz gráfica para el módulo de ventas.
- Integración de las operaciones de ventas con la interfaz gráfica.
- Desarrollo del módulo de reportes.
- Implementación de las funcionalidades adicionales que se definan durante las siguientes etapas del proyecto.

EXTRA: Considero que hace falta agregar un par de excepciones más para hacer que sea más apegado a la realidad.