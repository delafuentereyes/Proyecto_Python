import sqlite3

from datetime import datetime

from modelos.venta import Venta
from modelos.detalle_venta import DetalleVenta
from modelos.producto import Producto
from modelos.usuario import Usuario
from utilidades.conexion import conexion

CONSTANTES_VENTA = Venta

def convert_venta(fila: sqlite3.Row) -> Venta | None:
    """Convertir una fila de la BD en un objeto Venta"""
    if fila is None:
        return None

    detalles = []

    with conexion() as con:
        filas_detalles = con.execute("""SELECT dv.id AS detalle_id, dv.cantidad, dv.precio_unitario, p.id AS producto_id, 
                                     p.codigo, p.nombre, p.categoria, p.consola, p.condicion, p.precio_bruto, p.stock
                                     FROM detalles_venta dv INNER JOIN productos p ON dv.producto_id = p.id 
                                     WHERE dv.venta_id = ?
                                     ORDER BY dv.id""", (fila["id"],)).fetchall()
        
        usuario_fila = con.execute("SELECT * FROM usuarios WHERE id = ?", (fila["usuario_id"],)).fetchone()

    for detalle_fila in filas_detalles:
        producto = Producto(
            id=detalle_fila["producto_id"],
            codigo=detalle_fila["codigo"],
            nombre=detalle_fila["nombre"],
            categoria=detalle_fila["categoria"],
            consola=detalle_fila["consola"],
            condicion=detalle_fila["condicion"],
            precio_bruto=detalle_fila["precio_bruto"],
            stock=detalle_fila["stock"]
        )

        detalle = DetalleVenta(
            id=detalle_fila["detalle_id"],
            producto=producto,
            cantidad=detalle_fila["cantidad"],
            precio_unitario=detalle_fila["precio_unitario"]
        )

        detalles.append(detalle)

    usuario = Usuario(
        id=usuario_fila["id"],
        nombre_completo=usuario_fila["nombre_completo"],
        nombre_usuario=usuario_fila["nombre_usuario"],
        password=usuario_fila["password"],
        rol=usuario_fila["rol"]
    )

    return Venta(
        id=fila["id"],
        numero_factura=fila["numero_factura"],
        nombre_cliente=fila["nombre_cliente"],
        fecha=datetime.fromisoformat(fila["fecha"]),
        detalles=detalles,
        metodo_pago=fila["metodo_pago"],
        descuento=fila["descuento"],
        usuario=usuario,
        estado=fila["estado"]
    )

def leer_todas() -> list[Venta]:
    """Consultar todas las ventas"""
    with conexion() as con:
        filas = con.execute("SELECT * FROM ventas ORDER BY id").fetchall()
    return [convert_venta(fila) for fila in filas]

def leer_por_id(ven_id: int) -> Venta | None:
    """Buscar venta por ID de BD"""
    with conexion() as con:
        fila = con.execute("SELECT * FROM ventas WHERE id = ?", (ven_id,)).fetchone()
    return convert_venta(fila)

def leer_por_numero_factura(numero_factura: str) -> Venta | None:
    """Buscar venta por número de factura"""
    with conexion() as con:
        fila = con.execute("SELECT * FROM ventas WHERE numero_factura = ?", (numero_factura,)).fetchone()
    return convert_venta(fila)

def crear(ven: Venta) -> Venta:
    """Agregar una venta"""
    with conexion() as con:
        # Obtener el siguiente número de factura
        fila = con.execute("""SELECT MAX(CAST(SUBSTR(numero_factura, 5) AS INTEGER)) AS ultimo_numero
                           FROM ventas""").fetchone()
        
        consecutivo = (fila["ultimo_numero"] or 0) + 1
        ven.numero_factura = f"FAC-{consecutivo:04d}"

        # Guardar información general de la venta
        cursor = con.execute("""INSERT INTO ventas (numero_factura, nombre_cliente, fecha, metodo_pago, descuento, usuario_id, estado)
                             VALUES (?, ?, ?, ?, ?, ?, ?)""", (ven.numero_factura, ven.nombre_cliente, ven.fecha.isoformat(), 
                                                               ven.metodo_pago, ven.descuento, ven.usuario.id, ven.estado)
        )
        ven.id = cursor.lastrowid

        # Guardar detalles y descontar inventario
        for detalle in ven.detalles:
            con.execute("""INSERT INTO detalles_venta (venta_id, producto_id, cantidad, precio_unitario) 
                        VALUES (?, ?, ?, ?)""", (ven.id, detalle.producto.id, detalle.cantidad, detalle.precio_unitario)
            )

            cursor = con.execute("""UPDATE productos
                                 SET stock = stock - ?
                                 WHERE id = ? AND stock >= ?""", (detalle.cantidad, detalle.producto.id, detalle.cantidad)
            )

            if cursor.rowcount == 0:
                raise ValueError(f"Stock insuficiente para {detalle.producto.nombre}")
    return ven


def modificar(ven: Venta) -> Venta:
    """Modificar los valores de una venta"""
    with conexion() as con:
        # Devolver al inventario los productos originales
        filas_originales = con.execute("""SELECT producto_id, cantidad
                                       FROM detalles_venta
                                       WHERE venta_id = ?""", (ven.id,)).fetchall()

        for fila in filas_originales:
            con.execute("""UPDATE productos
                        SET stock = stock + ? 
                        WHERE id = ?""", (fila["cantidad"], fila["producto_id"]))

        # Actualizar información general de la venta
        con.execute("""UPDATE ventas
                    SET nombre_cliente = ?, metodo_pago = ?, descuento = ?
                    WHERE id = ?""", (ven.nombre_cliente, ven.metodo_pago, ven.descuento, ven.id)
        )

        # Eliminar los detalles anteriores
        con.execute("DELETE FROM detalles_venta WHERE venta_id = ?", (ven.id,)
        )

        # Guardar los nuevos detalles y descontar inventario
        for detalle in ven.detalles:
            con.execute("""INSERT INTO detalles_venta (venta_id, producto_id, cantidad, precio_unitario)
                        VALUES (?, ?, ?, ?)""", (ven.id, detalle.producto.id, detalle.cantidad, detalle.precio_unitario)
            )

            cursor = con.execute("""UPDATE productos
                                 SET stock = stock - ?
                                 WHERE id = ? AND stock >= ?""", (detalle.cantidad, detalle.producto.id, detalle.cantidad)
            )

            if cursor.rowcount == 0:
                raise ValueError(f"Stock insuficiente para {detalle.producto.nombre}")
    return ven

def cancelar(ven_id: int) -> bool:
    """Cancelar una venta"""
    with conexion() as con:
        # Consultar el estado actual
        venta = con.execute("SELECT estado FROM ventas WHERE id = ?", (ven_id,)).fetchone()

        if venta is None:
            return False

        if venta["estado"] != CONSTANTES_VENTA.ESTADOS_VENTAS[0]:
            return False

        # Recuperar los productos de la venta
        filas = con.execute("""SELECT producto_id, cantidad
                            FROM detalles_venta
                            WHERE venta_id = ?""", (ven_id,)).fetchall()

        # Devolver las cantidades al inventario
        for fila in filas:
            con.execute("""UPDATE productos
                        SET stock = stock + ?
                        WHERE id = ?""", (fila["cantidad"], fila["producto_id"])
            )

        # Cambiar el estado de la venta
        cursor = con.execute("""UPDATE ventas
                             SET estado = ?
                             WHERE id = ? AND estado = ?""", (CONSTANTES_VENTA.ESTADOS_VENTAS[1], ven_id, CONSTANTES_VENTA.ESTADOS_VENTAS[0])
        )
    return cursor.rowcount > 0
