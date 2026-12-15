from datetime import datetime

from modelos.venta import Venta
from modelos.detalle_venta import DetalleVenta
from repositorios import ventas_repo, productos_repo, usuarios_repo
from excepciones import app_excepciones

CONSTANTES_VENTAS = Venta

def validar(nombre_cliente: str, detalles: list[DetalleVenta], metodo_pago: str,
            usuario_id: int, venta_id: int | None = None):

    # Validar nombre del cliente
    nombre_cliente = nombre_cliente.strip()
    if not nombre_cliente:
        raise app_excepciones.DatosInvalidosError("El nombre del cliente es obligatorio", field="nombre_cliente")

    # Validar método de pago
    metodo_pago = metodo_pago.strip()
    if metodo_pago not in CONSTANTES_VENTAS.METODOS_PAGO:
        raise app_excepciones.DatosInvalidosError("El método de pago seleccionado no es válido", field="metodo_pago")

    # Validar usuario
    usuario = usuarios_repo.leer_por_id(usuario_id)
    if usuario is None:
        raise app_excepciones.UsuarioNoEncontradoError("El usuario que procesa la venta no existe")

    # Validar detalles de la venta
    if not detalles:
        raise app_excepciones.DatosInvalidosError("La venta debe contener al menos un producto", field="detalles")

    productos = []
    codigos_productos = []

    for detalle in detalles:
        # Validar cantidad
        if type(detalle.cantidad) is not int or detalle.cantidad <= 0:
            raise app_excepciones.DatosInvalidosError("La cantidad debe ser un número entero mayor que cero", field="cantidad")

        # Validar producto
        producto = productos_repo.leer_por_id(detalle.producto.id)
        if producto is None:
            raise app_excepciones.ProductoNoEncontradoError("Uno de los productos de la venta no existe")

        # Evitar productos duplicados
        if producto.id in codigos_productos:
            raise app_excepciones.DatosInvalidosError("No se puede repetir un producto en los detalles de la venta", field="detalles")
        codigos_productos.append(producto.id)
        
        # Validar inventario
        stock_disponible = producto.stock
        if venta_id is not None:
            venta_original = ventas_repo.leer_por_id(venta_id)
            for detalle_original in venta_original.detalles:
                if detalle_original.producto.id == producto.id:
                    stock_disponible += detalle_original.cantidad
                    break  
        if stock_disponible < detalle.cantidad:
            raise app_excepciones.StockInsuficienteError(f"No hay suficiente inventario para el producto {producto.nombre}")

        # Asignar precio vigente
        detalle.producto = producto
        detalle.precio_unitario = producto.precio_bruto

        productos.append(producto)
    return (nombre_cliente, detalles, metodo_pago, usuario, productos)

def crear(nombre_cliente: str, detalles: list[DetalleVenta],
          metodo_pago: str, usuario_id: int) -> Venta:

    try:
        (nombre_cliente, detalles, metodo_pago,
         usuario, productos) = validar(
            nombre_cliente, detalles, metodo_pago, usuario_id
        )

        # Calcular subtotal
        subtotal = sum(detalle.subtotal() for detalle in detalles)

        # Calcular descuento según método de pago
        descuento = 0

        if metodo_pago == "Efectivo":
            descuento = subtotal * 0.10
        elif metodo_pago == "SINPE":
            descuento = subtotal * 0.05

        # Crear objeto Venta
        venta = CONSTANTES_VENTAS(numero_factura = "", nombre_cliente = nombre_cliente, 
                                  fecha = datetime.now(), detalles = detalles, metodo_pago = metodo_pago,
                                  descuento = descuento, usuario  = usuario)

        # Descontar inventario
        for producto in productos:
            for detalle in detalles:
                if producto.id == detalle.producto.id:
                    producto.stock -= detalle.cantidad
                    break

        # Guardar venta
        resultado = ventas_repo.crear(venta)
        return resultado
    except app_excepciones.AppError:
        raise
    except Exception as error:
        raise Exception("No se pudo registrar la venta") from error
    
def leer_todos() -> list[Venta]:
    """Consultar todas las ventas"""
    return ventas_repo.leer_todas()

def leer_por_id(ven_id: int) -> Venta:
    """Consultar venta por ID"""
    venta = ventas_repo.leer_por_id(ven_id)

    if venta is None:
        raise app_excepciones.VentaNoEncontradaError("Esa venta no existe")
    return venta

def leer_por_numero_factura(numero_factura: str) -> Venta:
    """Consultar venta por número de factura"""
    venta = ventas_repo.leer_por_numero_factura(numero_factura)

    if venta is None:
        raise app_excepciones.VentaNoEncontradaError("Esa factura no existe")
    return venta

def modificar(ven_id: int, nombre_cliente: str,
              detalles: list[DetalleVenta], metodo_pago: str) -> Venta:

    try:
        # Buscar venta original
        venta_original = leer_por_id(ven_id)

        # Comprobar que la venta esté activa
        if venta_original.estado != CONSTANTES_VENTAS.ESTADOS_VENTAS[0]:
            raise app_excepciones.DatosInvalidosError("No se puede modificar una venta cancelada")

        # Validar nuevos datos
        (nombre_cliente, detalles, metodo_pago,
         usuario, productos) = validar(nombre_cliente, detalles, metodo_pago, 
                                       venta_original.usuario.id, ven_id)

        # Calcular subtotal
        subtotal = sum(detalle.subtotal() for detalle in detalles)

        # Calcular descuento
        descuento = 0

        if metodo_pago == "Efectivo":
            descuento = subtotal * 0.10
        elif metodo_pago == "SINPE":
            descuento = subtotal * 0.05

        # Devolver al inventario los productos originales
        for detalle_original in venta_original.detalles:
            detalle_original.producto.stock += detalle_original.cantidad

        # Descontar del inventario los nuevos productos
        for detalle in detalles:
            detalle.producto.stock -= detalle.cantidad

        # Crear venta modificada
        venta = CONSTANTES_VENTAS(
            numero_factura = venta_original.numero_factura,
            nombre_cliente = nombre_cliente,
            fecha = venta_original.fecha,
            detalles = detalles,
            metodo_pago = metodo_pago,
            descuento = descuento,
            usuario = venta_original.usuario,
            estado = venta_original.estado,
            id = venta_original.id
        )

        # Guardar modificación
        resultado = ventas_repo.modificar(venta)
        return resultado
    except app_excepciones.AppError:
        raise
    except Exception as error:
        raise Exception("No se modificó la venta") from error
    
def eliminar(ven_id: int) -> bool:
    try:
        # Buscar venta
        venta = leer_por_id(ven_id)

        # Comprobar que esté activa
        if venta.estado != CONSTANTES_VENTAS.ESTADOS_VENTAS[0]:
            raise app_excepciones.DatosInvalidosError(
                "La venta ya se encuentra cancelada"
            )

        # Cancelar venta
        resultado = ventas_repo.cancelar(ven_id)

        if resultado:
            # Devolver productos al inventario
            for detalle in venta.detalles:
                detalle.producto.stock += detalle.cantidad
        return resultado

    except app_excepciones.AppError:
        raise
    except Exception as error:
        raise Exception("No se canceló la venta") from error