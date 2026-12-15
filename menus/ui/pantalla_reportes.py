import tkinter as tk
from tkinter import ttk

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from menus.ui.elementos_visuales import (FONDO, FONDO_PANEL, FONDO_BOTON_EDIT, TEXTO, TEXTO_SUAVE, BORDE, ACENTO, etiqueta, boton, titulo, tabla_base)
from servicios import reportes_servicio as rs

class PantallaReportes(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=FONDO)
        self._construir()
        self.cargar()

    def _construir(self):
        encabezado = tk.Frame(self, bg=FONDO, padx=30, pady=20)
        encabezado.pack(fill="x")

        titulo(encabezado, "Reportes").pack(side="left")
        boton(encabezado, "Actualizar", self.cargar, color=FONDO_BOTON_EDIT).pack(side="right")

        # Contenedor del área desplazable
        marco_contenido = tk.Frame(self, bg=FONDO)
        marco_contenido.pack(fill="both", expand=True)

        self.canvas_contenido = tk.Canvas(
            marco_contenido,
            bg=FONDO,
            highlightthickness=0
        )
        self.canvas_contenido.pack(side="left", fill="both", expand=True)

        barra = ttk.Scrollbar(
            marco_contenido,
            orient="vertical",
            command=self.canvas_contenido.yview
        )
        barra.pack(side="right", fill="y")

        self.canvas_contenido.configure(yscrollcommand=barra.set)

        self._contenido = tk.Frame(
            self.canvas_contenido,
            bg=FONDO,
            padx=30
        )

        self._ventana_contenido = self.canvas_contenido.create_window((0, 0), window=self._contenido, anchor="nw")
        self._contenido.bind("<Configure>", self._actualizar_area)
        self.canvas_contenido.bind("<Configure>", self._ajustar_ancho)
        self.canvas_contenido.bind("<Enter>", self._activar_rueda)
        self.canvas_contenido.bind("<Leave>", self._desactivar_rueda)

        self._construir_indicadores()
        self._construir_graficos()
        self._construir_tablas()

    def _actualizar_area(self, evento):
        self.canvas_contenido.configure(scrollregion=self.canvas_contenido.bbox("all"))

    def _ajustar_ancho(self, evento):
        self.canvas_contenido.itemconfigure(self._ventana_contenido, width=evento.width)

    def _activar_rueda(self, evento):
        self.canvas_contenido.bind_all("<MouseWheel>", self._desplazar_rueda)

    def _desactivar_rueda(self, evento):
        self.canvas_contenido.unbind_all("<MouseWheel>")

    def _desplazar_rueda(self, evento):
        self.canvas_contenido.yview_scroll(int(-evento.delta / 120), "units")

    def _construir_indicadores(self):
        contenedor = tk.Frame(self._contenido, bg=FONDO)
        contenedor.pack(fill="x", pady=(0, 20))
        contenedor.columnconfigure((0, 1), weight=1)

        self.lbl_cantidad_ventas = self._crear_indicador(contenedor, "Ventas activas", 0)
        self.lbl_ingresos = self._crear_indicador(contenedor, "Ingresos netos", 1)

    def _crear_indicador(self, parent, nombre, columna):
        tarjeta = tk.Frame(
            parent, bg=FONDO_PANEL,
            padx=20, pady=15,
            highlightbackground=BORDE, highlightthickness=1
        )

        tarjeta.grid(
            row=0, column=columna,
            sticky="nsew", padx=(0, 10) if columna == 0 else (10, 0)
        )

        etiqueta(tarjeta, nombre, bg=FONDO_PANEL, fg=TEXTO_SUAVE).pack(anchor="w")

        valor = etiqueta(tarjeta, "0", bg=FONDO_PANEL, fg=ACENTO, font=("Segoe UI", 20, "bold"))
        valor.pack(anchor="w", pady=(5, 0))
        return valor

    def _construir_graficos(self):
        contenedor = tk.Frame(self._contenido, bg=FONDO)
        contenedor.pack(fill="both", expand=True, pady=(0, 20))

        contenedor.columnconfigure((0, 1), weight=1)

        panel_grafico = tk.Frame(
            contenedor, bg=FONDO_PANEL,
            padx=15, pady=15,
            highlightbackground=BORDE, highlightthickness=1
        )
        panel_grafico.grid(
            row=0, column=0,
            sticky="nsew", padx=(0, 10)
        )

        etiqueta(panel_grafico, "Ingresos netos por plataforma", bg=FONDO_PANEL, fg=TEXTO, font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(0, 10))

        self.figura = Figure(figsize=(5, 3), dpi=100)
        self.grafico = self.figura.add_subplot(111)

        self.canvas = FigureCanvasTkAgg(self.figura, master=panel_grafico)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

        panel_productos = tk.Frame(
            contenedor, bg=FONDO_PANEL,
            padx=15, pady=15,
            highlightbackground=BORDE, highlightthickness=1
        )
        panel_productos.grid(
            row=0, column=1,
            sticky="nsew", padx=(10, 0)
        )

        etiqueta(panel_productos, "Productos más vendidos", bg=FONDO_PANEL, fg=TEXTO, font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(0, 10))

        contenedor_productos, self.tabla_productos = tabla_base(
            panel_productos,
            ("nombre", "unidades"),
            ("Producto", "Unidades")
        )

        self.tabla_productos.column("nombre", width=250)
        self.tabla_productos.column("unidades", width=80, anchor="center")
        contenedor_productos.pack(fill="both", expand=True)

    def _construir_tablas(self):
        contenedor = tk.Frame(self._contenido, bg=FONDO)
        contenedor.pack(fill="both", expand=True, pady=(0, 20))

        contenedor.columnconfigure((0, 1), weight=1)

        panel_stock = tk.Frame(
            contenedor,
            bg=FONDO_PANEL, padx=15,
            pady=15, highlightbackground=BORDE,
            highlightthickness=1
        )
        panel_stock.grid(
            row=0, column=0,
            sticky="nsew", padx=(0, 10)
        )

        etiqueta(panel_stock, "Inventario con stock bajo", bg=FONDO_PANEL, fg=TEXTO, font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(0, 10))

        contenedor_stock, self.tabla_stock = tabla_base(
            panel_stock,
            ("nombre", "categoria", "stock", "estado"),
            ("Producto", "Categoría", "Stock", "Estado")
        )
        self.tabla_stock.column("nombre", width=190)
        self.tabla_stock.column("categoria", width=100)
        self.tabla_stock.column("stock", width=55, anchor="center")
        self.tabla_stock.column("estado", width=90, anchor="center")
        contenedor_stock.pack(fill="both", expand=True)

        panel_pagos = tk.Frame(
            contenedor, bg=FONDO_PANEL,
            padx=15, pady=15,
            highlightbackground=BORDE, highlightthickness=1
        )
        panel_pagos.grid(
            row=0, column=1,
            sticky="nsew", padx=(10, 0)
        )

        etiqueta(panel_pagos, "Métodos de pago", bg=FONDO_PANEL, fg=TEXTO, font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(0, 10))

        contenedor_pagos, self.tabla_pagos = tabla_base(
            panel_pagos,
            ("metodo", "cantidad"),
            ("Método de pago", "Ventas")
        )

        self.tabla_pagos.column("metodo", width=180)
        self.tabla_pagos.column("cantidad", width=90, anchor="center")
        contenedor_pagos.pack(fill="both", expand=True)

    def cargar(self):
        indicadores = rs.obtener_indicadores()

        self.lbl_cantidad_ventas.config(text=str(indicadores["cantidad_ventas"]))
        self.lbl_ingresos.config(text=f"₡{indicadores['ingresos_netos']:,.2f}")

        self._cargar_grafico()
        self._cargar_productos()
        self._cargar_stock()
        self._cargar_metodos_pago()

    def _cargar_grafico(self):
        datos = rs.obtener_ventas_por_plataforma()

        plataformas = list(datos.keys())
        ingresos = list(datos.values())
        self.grafico.clear()

        barras = self.grafico.bar(plataformas, ingresos, color=ACENTO)

        self.grafico.set_ylabel("Ingresos (₡)")
        self.grafico.set_title("Distribución por plataforma")
        self.grafico.tick_params(axis="x", labelsize=9)
        self.grafico.tick_params(axis="y", labelsize=8)

        # Agregar espacio en la parte superior del gráfico
        valor_maximo = max(ingresos) if ingresos else 0

        self.grafico.set_ylim(0, valor_maximo * 1.20 if valor_maximo > 0 else 1)
        self.grafico.bar_label(
            barras,
            labels=[f"₡{valor:,.0f}" for valor in ingresos],
            padding=4,
            fontsize=8
        )
        self.figura.tight_layout()
        self.canvas.draw()

    def _cargar_productos(self):
        self.tabla_productos.delete(*self.tabla_productos.get_children())

        productos = rs.obtener_productos_mas_vendidos()

        for producto in productos:
            self.tabla_productos.insert(
                "",
                "end",
                values=(
                    producto["nombre"],
                    producto["unidades"]
                )
            )

    def _cargar_stock(self):
        self.tabla_stock.delete(*self.tabla_stock.get_children())

        productos = rs.obtener_stock_bajo()
        for producto in productos:
            estado = "Agotado" if producto.stock == 0 else "Stock bajo"
            self.tabla_stock.insert(
                "",
                "end",
                values=(
                    producto.nombre,
                    producto.categoria,
                    producto.stock,
                    estado
                )
            )

    def _cargar_metodos_pago(self):
        self.tabla_pagos.delete(
            *self.tabla_pagos.get_children()
        )

        metodos = rs.obtener_metodos_pago()
        for metodo, cantidad in metodos.items():
            self.tabla_pagos.insert(
                "",
                "end",
                values=(metodo, cantidad)
            )