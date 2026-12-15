import tkinter as tk
from tkinter import ttk, messagebox

from menus.ui.elementos_visuales import (FONDO, FONDO_PANEL, PELIGRO, FUENTE_LABEL, FONDO_BOTON_AGG, FONDO_BOTON_EDIT,
                                         entrada, etiqueta, boton, titulo, tabla_base, centrar_formulario)
from servicios import productos_servicio as ps
from modelos.producto import Producto

class PantallaProductos(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=FONDO)
        self._codigo_busqueda = tk.StringVar()
        self._construir()
        self.cargar()

    def _construir(self):
        # Encabezado
        barra = tk.Frame(self, bg=FONDO, pady=12)
        barra.pack(fill="x", padx=20)

        titulo(barra, "Mantenimiento de productos").pack(side="left")
        boton(barra, "Agregar producto", self.agregar_producto, color=FONDO_BOTON_AGG).pack(side="right")

        # Tabla
        cont = tk.Frame(self, bg=FONDO)
        cont.pack(fill="both", expand=True, padx=20, pady=(0, 8))

        columnas = (
            "codigo", "nombre", "categoria",
            "consola", "condicion", "precio_bruto",
            "stock"
        )

        encabezados = (
            "Código", "Nombre", "Categoría", "Plataforma",
            "Condición", "Precio", "Stock"
        )

        contenedor_tabla, self._tabla = tabla_base(
            cont, columnas, encabezados
        )

        self._tabla.column("codigo", width=90, anchor="center")
        self._tabla.column("nombre", width=180, anchor="w")
        self._tabla.column("categoria", width=110, anchor="center")
        self._tabla.column("consola", width=110, anchor="center")
        self._tabla.column("condicion", width=90, anchor="center")
        self._tabla.column("precio_bruto", width=110, anchor="e")
        self._tabla.column("stock", width=60, anchor="center")

        contenedor_tabla.pack(fill="both", expand=True)

        # Barra de búsqueda
        busqueda = tk.Frame(self, bg=FONDO)
        busqueda.pack(fill="x", padx=20, pady=8)

        etiqueta(busqueda, "Buscar:").pack(side="left")
        entrada(busqueda, self._codigo_busqueda, width=22).pack(side="left", padx=8)

        boton(busqueda, "Buscar", self.buscar, color=FONDO_BOTON_EDIT).pack(side="left")
        boton(busqueda, "Limpiar", self.cargar,color="#78858B").pack(side="left", padx=8)

        # Barra inferior
        acc = tk.Frame(self, bg=FONDO)
        acc.pack(fill="x", padx=20, pady=(0, 14))

        self._lbl = etiqueta(acc, "", bg=FONDO)
        self._lbl.pack(side="left")

        boton(acc, "Eliminar", self._eliminar, color=PELIGRO).pack(side="right", padx=(8, 0))
        boton(acc, "Editar", self._editar, color=FONDO_BOTON_EDIT).pack(side="right")

    def cargar(self):
        self._codigo_busqueda.set("")

        for fila in self._tabla.get_children():
            self._tabla.delete(fila)

        productos = ps.leer_todos()
        for p in productos:
            self._insertar_producto(p)

        self._lbl.config(text=f"{len(productos)} registros")

    def buscar(self):
        texto = self._codigo_busqueda.get().strip().upper()
        if not texto:
            messagebox.showwarning("Búsqueda", "Ingrese un código, nombre o parte de ellos", parent=self)
            return

        for fila in self._tabla.get_children():
            self._tabla.delete(fila)

        productos = ps.leer_todos()
        encontrados = [
            p for p in productos
            if texto in p.codigo.upper() or texto in p.nombre.upper()
        ]

        for producto in encontrados:
            self._insertar_producto(producto)
        cantidad = len(encontrados)
        self._lbl.config(text=f"{cantidad} registros")

        if cantidad == 0:
            messagebox.showinfo("Búsqueda", "No se encontraron productos con ese código o nombre", parent=self)
            
    def _insertar_producto(self, p):
        # Los accesorios y figuras no tienen una plataforma asociada.
        plataforma = p.consola if p.categoria in ("Videojuego", "Consola") else "No aplica"

        self._tabla.insert(
            "", "end",
            iid=str(p.id),
            values=(
                p.codigo,
                p.nombre,
                p.categoria,
                plataforma,
                p.condicion,
                f"₡{p.precio_bruto:,.2f}",
                p.stock
            )
        )

    def _get_id_seleccionado(self):
        seleccion = self._tabla.selection()

        if not seleccion:
            messagebox.showwarning("Selección", "Seleccione un producto", parent=self)
            return None
        return int(seleccion[0])

    # Agregar producto
    def agregar_producto(self):
        FormularioProducto(
            self.winfo_toplevel(),
            producto=None,
            on_guardar=lambda _: self.cargar()
        )

    # Editar producto
    def _editar(self):
        producto_id = self._get_id_seleccionado()

        if producto_id is None:
            return
        try:
            producto = ps.leer_por_id(producto_id)

            FormularioProducto(
                self.winfo_toplevel(),
                producto=producto,
                on_guardar=lambda _: self.cargar()
            )
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)

    # Eliminar producto
    def _eliminar(self):
        producto_id = self._get_id_seleccionado()

        if producto_id is None:
            return
        try:
            producto = ps.leer_por_id(producto_id)
            confirmar = messagebox.askyesno("Confirmar eliminación", f"¿Desea eliminar el producto {producto.codigo} - {producto.nombre}?",
                                            parent=self)
            if confirmar:
                ps.eliminar(producto_id)
                self.cargar()
                messagebox.showinfo("Productos", "Producto eliminado correctamente", parent=self)
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)

class FormularioProducto(tk.Toplevel):
    def __init__(self, parent, producto: Producto | None = None, on_guardar=None):
        super().__init__(parent)
        self.title("Editar producto" if producto else "Agregar producto")
        self.configure(bg=FONDO)
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()

        self._producto = producto
        self._on_guardar = on_guardar

        # Variables de los campos
        self._nombre = tk.StringVar(value=producto.nombre if producto else "")
        self._categoria = tk.StringVar(value=producto.categoria if producto else "")
        self._consola = tk.StringVar(value=producto.consola if producto else "")
        self._condicion = tk.StringVar(value=producto.condicion if producto else "")
        self._precio_bruto = tk.StringVar(value=str(producto.precio_bruto) if producto else "")
        self._stock = tk.StringVar(value=str(producto.stock) if producto else "")

        self._construir()
        centrar_formulario(self, parent)

    def _construir(self):
        titulo(self, "Editar producto" if self._producto else "Agregar producto").pack(pady=(24, 4))

        frame = tk.Frame(self, bg=FONDO_PANEL)
        frame.pack(padx=24, pady=8, fill="x")

        # Campo nombre
        etiqueta(frame, "Nombre del producto", bg=FONDO_PANEL).pack(anchor="w", pady=(8, 2))
        entrada(frame, self._nombre, width=36).pack(fill="x", ipady=6)

        # Campo categoría
        etiqueta(frame, "Categoría", bg=FONDO_PANEL).pack(anchor="w", pady=(8, 2))
        self._cmb_categoria = ttk.Combobox(frame, textvariable=self._categoria,
                                           values=Producto.CATEGORIAS_PRODUCTOS, 
                                           state="readonly", width=34)
        self._cmb_categoria.pack(fill="x", ipady=4)
        self._cmb_categoria.bind("<<ComboboxSelected>>", self._actualizar_plataforma)

        # Campo plataforma
        etiqueta(frame, "Plataforma", bg=FONDO_PANEL).pack(anchor="w", pady=(8, 2))
        self._cmb_consola = ttk.Combobox(
            frame,
            textvariable=self._consola,
            values=Producto.CONSOLAS,
            state="readonly",
            width=34
        )
        self._cmb_consola.pack(fill="x", ipady=4)

        # Ajusta la plataforma según la categoría inicial.
        self._actualizar_plataforma()

        # Campo condición
        etiqueta(frame, "Condición", bg=FONDO_PANEL).pack(anchor="w", pady=(8, 2))
        ttk.Combobox(frame, textvariable=self._condicion, values=Producto.CONDICIONES_PRODUCTOS,
                     state="readonly", width=34).pack(fill="x", ipady=4)

        # Campo precio
        etiqueta(frame, "Precio bruto", bg=FONDO_PANEL).pack(anchor="w", pady=(8, 2))
        entrada(frame, self._precio_bruto, width=36).pack(fill="x", ipady=6)

        # Campo stock
        etiqueta(frame, "Stock", bg=FONDO_PANEL).pack(anchor="w", pady=(8, 2))
        entrada(frame, self._stock, width=36).pack(fill="x", ipady=6)

        # Mensaje de error
        self._msg = tk.Label(self, text="", bg=FONDO, fg=PELIGRO, font=FUENTE_LABEL, wraplength=320)
        self._msg.pack(pady=(6, 0))

        # Botones
        botones = tk.Frame(self, bg=FONDO)
        botones.pack(pady=(8, 24), padx=24, fill="x")

        boton(botones, "Cancelar", self.destroy, color=PELIGRO).pack(side="left")
        boton(botones, "Guardar", self._guardar).pack(side="right")

    def _actualizar_plataforma(self, evento=None):
        categoria = self._categoria.get()

        if categoria in ("Accesorio", "Figura"):
            self._consola.set("No aplica")
            self._cmb_consola.configure(state="disabled")
        else:
            self._cmb_consola.configure(state="readonly")

            if self._consola.get() == "No aplica":
                self._consola.set("")

    def _guardar(self):
        try:
            if self._producto is None:
                ps.crear(
                    self._nombre.get(),
                    self._categoria.get(),
                    self._consola.get(),
                    self._condicion.get(),
                    self._precio_bruto.get(),
                    self._stock.get()
                )
            else:
                ps.modificar(
                    self._producto.id,
                    self._nombre.get(),
                    self._categoria.get(),
                    self._consola.get(),
                    self._condicion.get(),
                    self._precio_bruto.get(),
                    self._stock.get()
                )
            if self._on_guardar:
                self._on_guardar(self._producto)
            messagebox.showinfo("Productos", "Producto guardado correctamente", parent=self)
            self.destroy()
        except Exception as e:
            self._msg.config(text=str(e))