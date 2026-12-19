import tkinter as tk
from tkinter import ttk, messagebox

from menus.ui.elementos_visuales import (FONDO, FONDO_PANEL, TEXTO, TEXTO_SUAVE, BORDE, PELIGRO, FONDO_BOTON_EDIT, FONDO_BOTON_AGG, FUENTE_LABEL, 
                                         entrada, etiqueta, boton, titulo, tabla_base, centrar_formulario)
from menus.ui.pantalla_factura import PantallaFactura
from modelos.detalle_venta import DetalleVenta
from repositorios import productos_repo
from servicios import ventas_servicio as vs
from utilidades import sesion_usuario

class PantallaVentas(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=FONDO)
        self._factura_busqueda = tk.StringVar()
        self._construir()
        self.cargar()

    def _construir(self):
        # Encabezado
        barra = tk.Frame(self, bg=FONDO, pady=12)
        barra.pack(fill="x", padx=20)

        titulo(barra, "Gestión de ventas").pack(side="left")
        boton(barra, "Registrar venta", self.registrar_venta, color=FONDO_BOTON_AGG).pack(side="right")

        # Tabla
        cont = tk.Frame(self, bg=FONDO)
        cont.pack(fill="both", expand=True, padx=20, pady=(0, 8))

        columnas = (
            "factura", "cliente", "fecha",
            "metodo_pago", "total", "vendedor", "estado"
        )

        encabezados = (
            "Factura", "Cliente", "Fecha",
            "Método de pago", "Total", "Vendedor", "Estado"
        )

        contenedor_tabla, self._tabla = tabla_base(cont, columnas, encabezados)
        self._tabla.column("factura", width=100, anchor="center")
        self._tabla.column("cliente", width=150, anchor="w")
        self._tabla.column("fecha", width=140, anchor="center")
        self._tabla.column("metodo_pago", width=120, anchor="center")
        self._tabla.column("total", width=120, anchor="e")
        self._tabla.column("vendedor", width=110, anchor="center")
        self._tabla.column("estado", width=90, anchor="center")

        contenedor_tabla.pack(fill="both", expand=True)

        # Barra de búsqueda
        busqueda = tk.Frame(self, bg=FONDO)
        busqueda.pack(fill="x", padx=20, pady=8)

        etiqueta(busqueda, "Buscar por factura:").pack(side="left")
        entrada(busqueda, self._factura_busqueda, width=22).pack(side="left", padx=8)
        boton(busqueda, "Buscar", self.buscar, color=FONDO_BOTON_EDIT).pack(side="left")
        boton(busqueda, "Limpiar", self.cargar, color="#78858B").pack(side="left", padx=8)

        # Barra inferior
        acc = tk.Frame(self, bg=FONDO)
        acc.pack(fill="x", padx=20, pady=(0, 14))

        self._lbl = etiqueta(acc, "", bg=FONDO)
        self._lbl.pack(side="left")
        self._btn_cancelar = boton(acc, "Cancelar venta", self._cancelar_venta, color=PELIGRO)
        self._btn_cancelar.pack(side="right", padx=(8, 0))
        self._btn_editar = boton(acc, "Editar", self._editar_venta, color=FONDO_BOTON_EDIT)
        self._btn_editar.pack(side="right", padx=(8, 0))
        self._btn_factura = boton(acc, "Ver factura", self._ver_factura, color="#78858B")
        self._btn_factura.pack(side="right", padx=(8, 0))

    def cargar(self):
        self._factura_busqueda.set("")
        for fila in self._tabla.get_children():
            self._tabla.delete(fila)
        try:
            ventas = vs.leer_todos()
            for venta in ventas:
                self._insertar_venta(venta)
            self._lbl.config(text=f"{len(ventas)} registros")
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)

    def buscar(self):
        texto = self._factura_busqueda.get().strip().upper()
        if not texto:
            messagebox.showwarning("Búsqueda", "Ingrese un número de factura o parte del número", parent=self)
            return

        for fila in self._tabla.get_children():
            self._tabla.delete(fila)

        try:
            ventas = vs.leer_todos()
            encontradas = [
                venta for venta in ventas
                if texto in venta.numero_factura.upper()
            ]

            for venta in encontradas:
                self._insertar_venta(venta)

            cantidad = len(encontradas)
            self._lbl.config(text=f"{cantidad} registros")

            if cantidad == 0:
                messagebox.showinfo("Búsqueda", "No se encontraron ventas con esa factura", parent=self)
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)

    def _insertar_venta(self, venta):
        self._tabla.insert(
            "", "end",
            iid=str(venta.id),
            values=(
                venta.numero_factura,
                venta.nombre_cliente,
                venta.fecha.strftime("%d/%m/%Y %H:%M"),
                venta.metodo_pago,
                f"₡{venta.total():,.2f}",
                venta.usuario.nombre_usuario,
                venta.estado
            )
        )

    def _get_id_seleccionado(self) -> int | None:
        seleccion = self._tabla.selection()
        if not seleccion:
            messagebox.showwarning("Selección", "Seleccione una venta", parent=self)
            return None

        return int(seleccion[0])

    def _ver_factura(self):
        venta_id = self._get_id_seleccionado()
        if venta_id is None:
            return
        try:
            venta = vs.leer_por_id(venta_id)
            PantallaFactura(self, venta)
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)

    def registrar_venta(self):
        FormularioVenta(self, on_guardar=self.cargar)

    def _cancelar_venta(self):
        venta_id = self._get_id_seleccionado()
        if venta_id is None:
            return

        try:
            venta = vs.leer_por_id(venta_id)
            if venta.estado != "Activa":
                messagebox.showwarning("Ventas", "Esta venta ya se encuentra cancelada", parent=self)
                return
            if messagebox.askyesno("Confirmar", f"¿Desea cancelar la venta {venta.numero_factura}?", parent=self):
                vs.eliminar(venta_id)
                self.cargar()
                messagebox.showinfo("Ventas", "La venta se canceló correctamente y el inventario fue actualizado", parent=self)
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)

    def _editar_venta(self):
        venta_id = self._get_id_seleccionado()

        if venta_id is None:
            return
        try:
            venta = vs.leer_por_id(venta_id)
            if venta.estado != "Activa":
                messagebox.showwarning("Ventas", "No se puede editar una venta cancelada", parent=self)
                return
            FormularioVenta(self, venta=venta, on_guardar=self.cargar)
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)

class FormularioVenta(tk.Toplevel):
    def __init__(self, parent, venta=None, on_guardar=None):
        super().__init__(parent)
        self.title("Editar venta" if venta else "Registrar venta")
        self.configure(bg=FONDO)
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()
        self._on_guardar = on_guardar
        self._venta = venta
        self._productos = []
        self._productos_disponibles = {}
        self._detalles = []

        # Variables del formulario
        self._nombre_cliente = tk.StringVar(value=venta.nombre_cliente if venta else "")
        self._producto_seleccionado = tk.StringVar()
        self._cantidad = tk.StringVar(value="1")
        self._metodo_pago = tk.StringVar(value=venta.metodo_pago if venta else "Efectivo")
        self._precio = tk.StringVar(value="Precio: ₡0.00")
        self._stock = tk.StringVar(value="Existencias: 0")
        self._subtotal = tk.StringVar(value="₡0.00")
        self._descuento = tk.StringVar(value="₡0.00")
        self._total = tk.StringVar(value="₡0.00")
        self._construir()
        self._cargar_productos()

        centrar_formulario(self, parent)

    def _construir(self):
        titulo(self, "Editar venta" if self._venta else "Registrar nueva venta").pack(pady=(18, 8))
        contenido = tk.Frame(self, bg=FONDO_PANEL)
        contenido.pack(padx=20, pady=8, fill="both")

        # Nombre del cliente
        etiqueta(contenido, "Nombre del cliente *", bg=FONDO_PANEL).pack(anchor="w", padx=12, pady=(10, 2))
        entrada(contenido, self._nombre_cliente, width=65).pack(fill="x", padx=12, ipady=5)

        # Selección de productos
        etiqueta(contenido, "Producto",bg=FONDO_PANEL).pack(anchor="w", padx=12, pady=(12, 2))

        self._cmb_producto = ttk.Combobox(contenido, textvariable=self._producto_seleccionado, state="readonly", width=60)
        self._cmb_producto.pack(fill="x", padx=12, ipady=4)
        self._cmb_producto.bind("<<ComboboxSelected>>", self._actualizar_producto)

        # Información del producto
        info = tk.Frame(contenido, bg=FONDO_PANEL)
        info.pack(fill="x", padx=12, pady=8)
        etiqueta(info, "Precio: ₡0.00", bg=FONDO_PANEL).pack(side="left")

        self._lbl_precio = info.winfo_children()[0]
        self._lbl_precio.config(textvariable=self._precio)

        etiqueta(info, "Existencias: 0", bg=FONDO_PANEL).pack(side="right")
        self._lbl_stock = info.winfo_children()[1]
        self._lbl_stock.config(textvariable=self._stock)

        # Cantidad y botón agregar
        fila_cantidad = tk.Frame(contenido, bg=FONDO_PANEL)
        fila_cantidad.pack(fill="x", padx=12, pady=(2, 12))

        etiqueta(fila_cantidad, "Cantidad:",bg=FONDO_PANEL).pack(side="left")
        entrada(fila_cantidad, self._cantidad, width=10).pack(side="left", padx=8)

        boton(fila_cantidad, "Agregar producto", self._agregar_producto,color=FONDO_BOTON_AGG).pack(side="right")

        # Tabla de productos agregados
        etiqueta(self, "Detalle de la venta", bg=FONDO).pack(anchor="w", padx=20, pady=(8, 4))

        columnas = (
            "codigo", "producto", "cantidad",
            "precio", "subtotal"
        )

        encabezados = (
            "Código", "Producto", "Cantidad",
            "Precio unitario", "Subtotal"
        )

        contenedor, self._tabla = tabla_base(self, columnas, encabezados)
        self._tabla.column("codigo", width=90)
        self._tabla.column("producto", width=180)
        self._tabla.column("cantidad", width=75)
        self._tabla.column("precio", width=115)
        self._tabla.column("subtotal", width=115)

        contenedor.pack(fill="both", expand=True,padx=20, pady=4)

        # Quitar producto
        boton(self, "Quitar producto", self._quitar_producto, color=PELIGRO).pack(anchor="e", padx=20, pady=5)

        # Método de pago
        pago = tk.Frame(self, bg=FONDO)
        pago.pack(fill="x", padx=20, pady=8)

        etiqueta(pago, "Método de pago:", bg=FONDO).pack(side="left")
        ttk.Combobox(pago, textvariable=self._metodo_pago, values=("Efectivo", "SINPE", "Tarjeta"), state="readonly", width=18).pack(side="left", padx=8)
        self._metodo_pago.trace_add("write", lambda *args: self._actualizar_resumen())

        # Resumen
        resumen = tk.Frame(self, bg=FONDO_PANEL, padx=15, pady=10)
        resumen.pack(fill="x", padx=20, pady=5)

        fila = tk.Frame(resumen, bg=FONDO_PANEL)
        fila.pack(fill="x")

        etiqueta(fila, "Subtotal:", bg=FONDO_PANEL).pack(side="left")
        etiqueta(fila, "", bg=FONDO_PANEL, textvariable=self._subtotal).pack(side="right")

        fila = tk.Frame(resumen, bg=FONDO_PANEL)
        fila.pack(fill="x", pady=3)

        etiqueta(fila, "Descuento:", bg=FONDO_PANEL).pack(side="left")
        etiqueta(fila, "",bg=FONDO_PANEL,textvariable=self._descuento).pack(side="right")

        fila = tk.Frame(resumen, bg=FONDO_PANEL)
        fila.pack(fill="x", pady=(4, 0))

        etiqueta(fila, "TOTAL:", bg=FONDO_PANEL, font=("Segoe UI", 11, "bold")).pack(side="left")
        etiqueta(fila, "", bg=FONDO_PANEL, font=("Segoe UI", 11, "bold"), textvariable=self._total).pack(side="right")

        # Mensaje de error
        self._msg = tk.Label(self, text="", bg=FONDO, fg=PELIGRO, font=FUENTE_LABEL, wraplength=500)
        self._msg.pack(pady=(5, 0))

        # Botones
        botones = tk.Frame(self, bg=FONDO)
        botones.pack(fill="x", padx=20, pady=(8, 18))

        boton(botones, "Cancelar", self.destroy, color=PELIGRO).pack(side="left")
        boton(botones, "Guardar cambios" if self._venta else "Registrar venta", self._guardar).pack(side="right")

    def _cargar_productos(self):
        try:
            self._productos = productos_repo.leer_todos()
            self._productos_disponibles = {}

            for p in self._productos:
                stock_disponible = p.stock
                if self._venta:
                    for detalle in self._venta.detalles:
                        if detalle.producto.id == p.id:
                            stock_disponible += detalle.cantidad
                            break
                if stock_disponible > 0:
                    self._productos_disponibles[f"{p.codigo} - {p.nombre}"] = p

            opciones = list(self._productos_disponibles.keys())
            self._cmb_producto["values"] = opciones

            if opciones:
                self._cmb_producto.current(0)
                self._actualizar_producto()
            else:
                self._precio.set("Sin productos disponibles")
                self._stock.set("Existencias: 0")

            # Cargar los productos originales de la venta
            if self._venta:
                for detalle_original in self._venta.detalles:
                    producto = next((p for p in self._productos if p.id == detalle_original.producto.id), None)

                    if producto:
                        self._detalles.append(
                            DetalleVenta(
                                producto=producto,
                                cantidad=detalle_original.cantidad,
                                precio_unitario=producto.precio_bruto
                            )
                        )
                self._actualizar_tabla()
                self._actualizar_resumen()
                self._actualizar_producto()
        except Exception as e:
            self._msg.config(text=str(e))

    def _actualizar_producto(self, evento=None):
        nombre = self._producto_seleccionado.get()
        producto = self._productos_disponibles.get(nombre)

        if producto is None:
            return
        cantidad_agregada = sum(d.cantidad for d in self._detalles if d.producto.id == producto.id)

        stock_original = 0
        if self._venta:
            for detalle in self._venta.detalles:
                if detalle.producto.id == producto.id:
                    stock_original = detalle.cantidad
                    break
        disponible = producto.stock + stock_original - cantidad_agregada

        self._precio.set(f"Precio: ₡{producto.precio_bruto:,.2f}")
        self._stock.set(f"Existencias disponibles: {disponible}")

    def _agregar_producto(self):
        self._msg.config(text="")

        nombre = self._producto_seleccionado.get()
        producto = self._productos_disponibles.get(nombre)

        if producto is None:
            self._msg.config(text="Seleccione un producto disponible")
            return

        texto_cantidad = self._cantidad.get().strip()

        if not texto_cantidad.isdigit():
            self._msg.config(text="La cantidad debe ser un número entero positivo")
            return

        cantidad = int(texto_cantidad)

        if cantidad <= 0:
            self._msg.config(text="La cantidad debe ser mayor que cero")
            return

        detalle_existente = next((d for d in self._detalles if d.producto.id == producto.id), None)
        cantidad_actual = (detalle_existente.cantidad if detalle_existente else 0)

        stock_original = 0

        if self._venta:
            for detalle in self._venta.detalles:
                if detalle.producto.id == producto.id:
                    stock_original = detalle.cantidad
                    break

        stock_disponible = producto.stock + stock_original

        if cantidad_actual + cantidad > stock_disponible:
            self._msg.config(
                text=(
                    f"Existencias insuficientes para {producto.nombre}. "
                    f"Disponibles: {stock_disponible - cantidad_actual}"
                )
            )
            return

        if detalle_existente:
            detalle_existente.cantidad += cantidad
        else:
            detalle = DetalleVenta(
                producto=producto,
                cantidad=cantidad,
                precio_unitario=producto.precio_bruto
            )
            self._detalles.append(detalle)

        self._cantidad.set("1")
        self._actualizar_tabla()
        self._actualizar_producto()
        self._actualizar_resumen()

    def _actualizar_tabla(self):
        for fila in self._tabla.get_children():
            self._tabla.delete(fila)
            
        for detalle in self._detalles:
            self._tabla.insert(
                "", "end",
                iid=str(detalle.producto.id),
                values=(
                    detalle.producto.codigo,
                    detalle.producto.nombre,
                    detalle.cantidad,
                    f"₡{detalle.precio_unitario:,.2f}",
                    f"₡{detalle.subtotal():,.2f}"
                )
            )

    def _quitar_producto(self):
        seleccion = self._tabla.selection()
        if not seleccion:
            messagebox.showwarning("Detalle de venta", "Seleccione un producto de la tabla", parent=self)
            return

        producto_id = int(seleccion[0])
        self._detalles = [
            d for d in self._detalles
            if d.producto.id != producto_id
        ]
        self._actualizar_tabla()
        self._actualizar_producto()
        self._actualizar_resumen()

    def _actualizar_resumen(self):
        subtotal = sum(detalle.subtotal() for detalle in self._detalles)

        descuento = 0
        if self._metodo_pago.get() == "Efectivo":
            descuento = subtotal * 0.10
        elif self._metodo_pago.get() == "SINPE":
            descuento = subtotal * 0.05

        total = subtotal - descuento

        self._subtotal.set(f"₡{subtotal:,.2f}")
        self._descuento.set(f"₡{descuento:,.2f}")
        self._total.set(f"₡{total:,.2f}")

    def _guardar(self):
        self._msg.config(text="")
        try:
            if not self._nombre_cliente.get().strip():
                raise ValueError("El nombre del cliente es obligatorio")
            if not self._detalles:
                raise ValueError("Agregue al menos un producto a la venta")

            if self._venta:
                venta = vs.modificar(
                    self._venta.id,
                    self._nombre_cliente.get(),
                    self._detalles,
                    self._metodo_pago.get()
                )
                mensaje = f"Venta {venta.numero_factura} actualizada correctamente"
            else:
                usuario = sesion_usuario.usuario_actual()

                if usuario is None:
                    raise ValueError("No hay un usuario autenticado")
                venta = vs.crear(
                    self._nombre_cliente.get(),
                    self._detalles,
                    self._metodo_pago.get(),
                    usuario.id
                )
                mensaje = f"Venta {venta.numero_factura} registrada correctamente"
            messagebox.showinfo("Ventas", mensaje, parent=self)

            if self._on_guardar:
                self._on_guardar()
            self.destroy()
        except Exception as e:
            self._msg.config(text=str(e))