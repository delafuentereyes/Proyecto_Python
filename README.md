# Proyecto_Python
1. Nombre del proyecto: Sistema para Manejo de Inventario y Ventas para Tienda de Videojuegos en Puriscal

2. Descripción breve: En la versión actual del sistema, se permite realizar acciones CRUD para los usuarios, productos y las ventas del negocio.

3. Problemas que busca resolver: El proyecto busca facilitar la administración de una tienda de videojuegos mediante un sistema que permita controlar el inventario, gestionar usuarios y registrar ventas de forma organizada.

4. Principales funcionalidades:

- Registro, consulta, búsqueda, modificación y eliminación de productos.
- Administración de usuarios y sus roles.
- Registro, consulta, búsqueda, modificación y cancelación de ventas.
- Control automático del inventario al registrar o cancelar ventas.
- Aplicación de descuentos según el método de pago.

5. Cómo ejecutar el proyecto: Se ejecuta desde el archivo 'main.py'

6. Estructura general del proyecto:

Proyecto_Python/
├── main.py             # Donde se ejecuta el sistema
├── console_helpers.py  # Almacena el código necesario para que el usuario pueda dejar sin modificar los datos que no desea modificar.
├── menus/              # Carpeta que almacena los menús o las "vistas" de productos, usuarios y ventas.
├── modelos/            # Carpeta que almacena los modelos de producto, usuario, venta y detalle de venta.
├── repositorios/       # Almacena los repositorios de usuarios, ventas y productos.
├── servicios/          # Almacena los servicios de usuarios, ventas y productos.
└── excepciones/        # Almacena las excepciones globales que se utilizan en varios segmentos del sistema.
