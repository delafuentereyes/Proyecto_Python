import tkinter as tk

from menus.ui.elementos_visuales import (FONDO, FONDO_PANEL, TEXTO, TEXTO_SUAVE, BORDE, PELIGRO, etiqueta, boton, titulo, tabla_base, centrar_formulario)

class PantallaFactura(tk.Toplevel):
    def __init__(self, parent, venta):
        super().__init__(parent)
        self.title(f"Factura {venta.numero_factura}")
        self.configure(bg=FONDO)
        self.resizable(False, False)
        self.transient(parent)

        self._venta = venta
        self._construir()
        centrar_formulario(self, parent)

    def _construir(self):
        # Encabezado
        encabezado = tk.Frame(self, bg=FONDO_PANEL, padx=20, pady=15)
        encabezado.pack(fill="x", padx=20, pady=(20, 10))

        titulo(encabezado, "Tienda de Videojuegos").pack()
        etiqueta(encabezado, "COMPROBANTE DE VENTA", bg=FONDO_PANEL).pack(pady=(4, 8))
        etiqueta(encabezado, self._venta.numero_factura, bg=FONDO_PANEL, font=("Segoe UI", 12, "bold")).pack()

        # Información de la venta
        info = tk.Frame(self, bg=FONDO_PANEL, padx=15, pady=12)
        info.pack(fill="x", padx=20, pady=5)

        datos = (
            ("Cliente:", self._venta.nombre_cliente),
            ("Fecha:", self._venta.fecha.strftime("%d/%m/%Y %H:%M")),
            ("Vendedor:", self._venta.usuario.nombre_usuario),
            ("Método de pago:", self._venta.metodo_pago),
            ("Estado:", self._venta.estado)
        )

        for nombre, valor in datos:
            fila = tk.Frame(info, bg=FONDO_PANEL)
            fila.pack(fill="x", pady=2)

            etiqueta(fila, nombre, bg=FONDO_PANEL).pack(side="left")
            color = PELIGRO if nombre == "Estado:" and self._venta.estado == "Cancelada" else TEXTO
            tk.Label(fila, text=valor, bg=FONDO_PANEL, fg=color, font=("Segoe UI", 9, "bold")).pack(side="right")

        # Detalle de productos
        etiqueta(self, "Detalle de la venta", bg=FONDO).pack(anchor="w", padx=20, pady=(12, 5))

        columnas = ("codigo", "producto", "cantidad", "precio", "subtotal")
        encabezados = ("Código", "Producto", "Cant.", "Precio unitario", "Subtotal")

        contenedor, self._tabla = tabla_base(self, columnas, encabezados)

        self._tabla.column("codigo", width=90, anchor="center")
        self._tabla.column("producto", width=180, anchor="w")
        self._tabla.column("cantidad", width=55, anchor="center")
        self._tabla.column("precio", width=115, anchor="e")
        self._tabla.column("subtotal", width=115, anchor="e")

        contenedor.pack(fill="both", expand=True, padx=20, pady=5)

        for detalle in self._venta.detalles:
            self._tabla.insert(
                "",
                "end",
                values=(
                    detalle.producto.codigo,
                    detalle.producto.nombre,
                    detalle.cantidad,
                    f"₡{detalle.precio_unitario:,.2f}",
                    f"₡{detalle.subtotal():,.2f}"
                )
            )

        # Resumen
        resumen = tk.Frame(self, bg=FONDO_PANEL, padx=15, pady=12)
        resumen.pack(fill="x", padx=20, pady=8)

        datos_resumen = (
            ("Subtotal:", self._venta.subtotal(), False),
            ("Descuento:", self._venta.descuento, False),
            ("TOTAL:", self._venta.total(), True)
        )

        for nombre, valor, destacado in datos_resumen:
            fila = tk.Frame(resumen, bg=FONDO_PANEL)
            fila.pack(fill="x", pady=3)

            fuente = ("Segoe UI", 11, "bold") if destacado else ("Segoe UI", 9)
            etiqueta(fila, nombre, bg=FONDO_PANEL, font=fuente).pack(side="left")
            etiqueta(fila, f"₡{valor:,.2f}", bg=FONDO_PANEL, font=fuente).pack(side="right")

        # Pie de factura
        etiqueta(self, "Gracias por su compra!", bg=FONDO, fg=TEXTO_SUAVE).pack(pady=(5, 10))
        boton(self, "Cerrar", self.destroy).pack(pady=(0, 18))