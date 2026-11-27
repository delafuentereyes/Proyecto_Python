import tkinter as tk
from tkinter import messagebox

from menus.ui.elementos_visuales import (FONDO, FONDO_PANEL, PELIGRO, FUENTE_LABEL, FONDO_BOTON_AGG, FONDO_BOTON_EDIT, entrada, etiqueta, boton, titulo, tabla_base)
from servicios import productos_servicio as ps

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
            "Código", "Nombre", "Categoría", "Consola",
            "Condición", "Precio", "Stock"
        )

        contenedor_tabla, self._tabla = tabla_base(cont, columnas, encabezados)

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

        etiqueta(busqueda, "Buscar por código:").pack(side="left")

        entrada(busqueda, self._codigo_busqueda, width=22).pack(side="left", padx=8)

        boton(busqueda, "Buscar", self.buscar, color=FONDO_BOTON_EDIT).pack(side="left")

        boton(busqueda, "Limpiar", self.cargar, color="#78858B").pack(side="left", padx=8)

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
            messagebox.showwarning(
                "Búsqueda",
                "Ingrese un código o parte del código del producto",
                parent=self
            )
            return

        for fila in self._tabla.get_children():
            self._tabla.delete(fila)

        productos = ps.leer_todos()

        encontrados = [
            p for p in productos
            if texto in p.codigo.upper()
        ]

        for producto in encontrados:
            self._insertar_producto(producto)

        cantidad = len(encontrados)
        self._lbl.config(text=f"{cantidad} registros")

        if cantidad == 0:
            messagebox.showinfo(
                "Búsqueda",
                "No se encontraron productos con ese código",
                parent=self
            )


    def _insertar_producto(self, p):
        self._tabla.insert(
            "", "end",
            iid=str(p.id),
            values=(
                p.codigo,
                p.nombre,
                p.categoria,
                p.consola,
                p.condicion,
                f"₡{p.precio_bruto:,.2f}",
                p.stock
            )
        )

    def _get_id_seleccionado(self):
        seleccion = self._tabla.selection()

        if not seleccion:
            messagebox.showwarning(
                "Selección",
                "Seleccione un producto",
                parent=self
            )
            return None
        return int(seleccion[0])

    def agregar_producto(self):
        messagebox.showinfo(
            "Productos",
            "El formulario de creación más adelante",
            parent=self
        )

    def _editar(self):
        self._get_id_seleccionado()

    def _eliminar(self):
        self._get_id_seleccionado()
