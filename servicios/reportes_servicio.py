from repositorios import ventas_repo, productos_repo

def obtener_indicadores():
    """Obtener los indicadores generales de ventas"""
    ventas = ventas_repo.leer_todas()

    ventas_activas = [
        venta for venta in ventas
        if venta.estado == "Activa"
    ]

    cantidad_ventas = len(ventas_activas)
    ingresos_netos = sum(venta.total() for venta in ventas_activas)

    return {
        "cantidad_ventas": cantidad_ventas,
        "ingresos_netos": ingresos_netos
    }


def obtener_ventas_por_plataforma():
    """Obtener los ingresos netos agrupados por plataforma"""
    ventas = ventas_repo.leer_todas()

    plataformas = {
        "PlayStation": 0,
        "Nintendo": 0,
        "XBOX": 0
    }

    for venta in ventas:
        if venta.estado != "Activa":
            continue

        subtotal_venta = venta.subtotal()
        if subtotal_venta <= 0:
            continue

        for detalle in venta.detalles:
            plataforma = detalle.producto.consola
            if plataforma in plataformas:
                subtotal_detalle = detalle.subtotal()
                descuento_proporcional = (subtotal_detalle / subtotal_venta) * venta.descuento
                ingreso_neto = (subtotal_detalle - descuento_proporcional)
                plataformas[plataforma] += ingreso_neto
    return plataformas

def obtener_productos_mas_vendidos():
    """Obtener los cinco productos más vendidos"""
    ventas = ventas_repo.leer_todas()

    productos = {}

    for venta in ventas:
        if venta.estado != "Activa":
            continue

        for detalle in venta.detalles:
            producto_id = detalle.producto.id

            if producto_id not in productos:
                productos[producto_id] = {
                    "nombre": detalle.producto.nombre,
                    "unidades": 0
                }

            productos[producto_id]["unidades"] += detalle.cantidad

    resultado = sorted(productos.values(), key=lambda producto: producto["unidades"], reverse=True)
    return resultado[:5]

def obtener_stock_bajo():
    """Obtener productos con existencias bajas"""
    return list(productos_repo.generar_stock_bajo())

def obtener_metodos_pago():
    """Obtener la cantidad de ventas por método de pago"""
    ventas = ventas_repo.leer_todas()

    metodos = {
        "Efectivo": 0,
        "Tarjeta": 0,
        "SINPE": 0
    }

    for venta in ventas:
        if venta.estado != "Activa":
            continue
        metodos[venta.metodo_pago] += 1
    return metodos