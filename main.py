

from modelos.detalle_venta import DetalleVenta

from servicios import productos_servicio
from servicios import usuarios_servicio
from servicios import ventas_servicio


# ==========================================
# FUNCIONES DE PRESENTACION
# ==========================================

def imprimir_factura(venta):
    print("\n" + "=" * 55)
    print("                 TIENDA DE VIDEOJUEGOS")
    print("                    FACTURA DE VENTA")
    print("=" * 55)

    print(f"Factura: {venta.numero_factura}")
    print(f"Fecha: {venta.fecha}")
    print(f"Cliente: {venta.nombre_cliente}")
    print(f"Vendedor: {venta.usuario.nombre_completo}")

    print("-" * 65)
    print(f"{'Producto':<28} {'Cant.':>5} {'Precio':>13} {'Total':>13}")
    print("-" * 65)

    for detalle in venta.detalles:
        descripcion = f"{detalle.producto.categoria} {detalle.producto.nombre}"

    print(
        f"{descripcion:<28} "
        f"{detalle.cantidad:>5} "
        f"{'₡' + format(detalle.precio_unitario, ',.2f'):>13} "
        f"{'₡' + format(detalle.subtotal(), ',.2f'):>13}"
    )

    print("-" * 55)
    print(f"{'Subtotal:':>41} ₡{venta.subtotal():>11,.2f}")
    print(f"{'Descuento:':>41} ₡{venta.descuento:>11,.2f}")
    print(f"{'TOTAL:':>41} ₡{venta.total():>11,.2f}")

    print(f"\nMétodo de pago: {venta.metodo_pago}")
    print(f"Estado: {venta.estado}")
    print("=" * 55)


def reportar_creacion(venta, stock_anterior, stock_actual):
    print("\n" + "=" * 45)
    print("           REPORTE DE OPERACION")
    print("=" * 45)

    print("Operación: Registro de venta")
    print(f"Factura: {venta.numero_factura}")
    print("Resultado: Exitosa")

    print(f"Productos vendidos: {sum(d.cantidad for d in venta.detalles)} unidades")
    print(f"Inventario anterior: {stock_anterior}")
    print(f"Inventario actual: {stock_actual}")

    print(f"Total de la venta: ₡{venta.total():,.2f}")
    print("=" * 45)


def reportar_modificacion(
    venta,
    cantidad_anterior,
    metodo_anterior,
    total_anterior,
    stock_actual
):
    print("\n" + "=" * 45)
    print("           REPORTE DE OPERACION - MODIFICAR")
    print("=" * 45)

    print("Operación: Modificación de venta")
    print(f"Factura: {venta.numero_factura}")
    print("Resultado: Exitosa")

    cantidad_actual = sum(d.cantidad for d in venta.detalles)

    print(f"Cantidad anterior: {cantidad_anterior}")
    print(f"Cantidad actual: {cantidad_actual}")

    print(f"Método anterior: {metodo_anterior}")
    print(f"Método actual: {venta.metodo_pago}")

    print(f"Total anterior: ₡{total_anterior:,.2f}")
    print(f"Total actual: ₡{venta.total():,.2f}")

    print(f"Inventario actual: {stock_actual}")
    print("=" * 45)


def reportar_cancelacion(
    venta,
    resultado,
    cantidad_devuelta,
    stock_actual
):
    print("\n" + "=" * 45)
    print("           REPORTE DE OPERACION - CANCELAR")
    print("=" * 45)

    print("Operación: Cancelación de venta")
    print(f"Factura: {venta.numero_factura}")
    print(f"Resultado: {'Exitosa' if resultado else 'Fallida'}")

    print("Estado anterior: Activa")
    print(f"Estado actual: {venta.estado}")

    print(f"Unidades devueltas: {cantidad_devuelta}")
    print(f"Inventario actual: {stock_actual}")
    print("=" * 45)


# ==========================================
# DATOS DE PRUEBA
# ==========================================

# Crear producto
producto = productos_servicio.crear(
    "VG001",
    "The Witcher 3",
    "Videojuego",
    "PlayStation",
    "Nuevo",
    20000,
    10
)


# Crear usuario
usuario = usuarios_servicio.crear(
    "Usuario de prueba",
    "vendedor1",
    "123456",
    "Vendedor"
)


# ==========================================
# REGISTRAR VENTA
# ==========================================

stock_anterior = producto.stock

detalle = DetalleVenta(
    producto=producto,
    cantidad=2,
    precio_unitario=producto.precio_bruto
)

venta = ventas_servicio.crear(
    "Cliente de prueba",
    [detalle],
    "Efectivo",
    usuario.id
)

imprimir_factura(venta)

reportar_creacion(
    venta,
    stock_anterior,
    producto.stock
)


# ==========================================
# MODIFICAR VENTA
# ==========================================

cantidad_anterior = sum(d.cantidad for d in venta.detalles)
metodo_anterior = venta.metodo_pago
total_anterior = venta.total()

detalle_modificado = DetalleVenta(
    producto=producto,
    cantidad=3,
    precio_unitario=producto.precio_bruto
)

venta = ventas_servicio.modificar(
    venta.id,
    "Cliente de prueba",
    [detalle_modificado],
    "SINPE"
)

# Consultar nuevamente la venta actualizada
venta = ventas_servicio.leer_por_id(venta.id)

reportar_modificacion(
    venta,
    cantidad_anterior,
    metodo_anterior,
    total_anterior,
    producto.stock
)


# ==========================================
# CANCELAR VENTA
# ==========================================

cantidad_devuelta = sum(d.cantidad for d in venta.detalles)

resultado = ventas_servicio.eliminar(venta.id)

# Consultar nuevamente la venta para obtener su estado actualizado
venta = ventas_servicio.leer_por_id(venta.id)

reportar_cancelacion(
    venta,
    resultado,
    cantidad_devuelta,
    producto.stock
)
