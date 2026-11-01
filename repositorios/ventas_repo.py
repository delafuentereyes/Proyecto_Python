from modelos.venta import Venta

CONSTANTES_VENTA = Venta
ventas: list[Venta] = []
_ultimo_id_ = 0


def crear(ven: Venta) -> Venta:
    """Agregar una venta"""
    global _ultimo_id_
    _ultimo_id_ += 1

    ven.id = _ultimo_id_
    ventas.append(ven)
    return ven

def modificar(ven: Venta) -> Venta:
    """Modificar los valores de una venta"""
    for v in ventas:
        if ven.id == v.id:
            v.numero_factura = ven.numero_factura
            v.nombre_cliente = ven.nombre_cliente
            v.fecha = ven.fecha
            v.detalles = ven.detalles
            v.metodo_pago = ven.metodo_pago
            v.descuento = ven.descuento
            v.usuario = ven.usuario
            break
    return ven

def cancelar(ven_id: int) -> bool:
    """Cancelar una venta"""
    cancelada = False
    for v in ventas:
        if ven_id == v.id:
            v.estado = CONSTANTES_VENTA.ESTADOS_VENTAS[1] # [1] "Cancelada" - [0] "Activa"
            cancelada = True
            break
    return cancelada


def leer_todas() -> list[Venta]:
    """Consultar todas las ventas"""
    return ventas

def leer_por_id(ven_id: int) -> Venta:
    """Buscar venta por ID de BD"""
    venta: Venta
    for v in ventas:
        if ven_id == v.id:
            venta = v
            break
    return venta

def leer_por_numero_factura(numero_factura: str) -> Venta:
    """Buscar venta por número de factura"""
    venta: Venta
    for v in ventas:
        if numero_factura == v.numero_factura:
            venta = v
            break
    return venta