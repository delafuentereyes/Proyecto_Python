import tkinter as tk

from menus.ui.elementos_visuales import (etiqueta, titulo, boton, FONDO, FONDO_PANEL, TEXTO, ACENTO, BORDE)
from menus.ui.pantalla_usuarios import PantallaUsuarios
from menus.ui.pantalla_productos import PantallaProductos
from menus.ui.pantalla_ventas import PantallaVentas
from menus.ui.pantalla_reportes import PantallaReportes

from utilidades import sesion_usuario

class PantallaHome(tk.Frame):
    def __init__(self, parent, on_logout):
        super().__init__(parent, bg=FONDO)
        self.on_logout = on_logout
        self.usuario = sesion_usuario.usuario_actual()
        self._construir()

    def _construir(self):
        # Navbar
        self.header = tk.Frame(self, bg=ACENTO, padx=25, pady=15)
        self.header.pack(fill="x")
        self._contenido = tk.Frame(self, bg=FONDO)
        self._contenido.pack(fill="both", expand=True)
        self._mostrar_home()

    def _actualizar_header(self, seccion=None):
        for widget in self.header.winfo_children():
            widget.destroy()

        if seccion is None:
            etiqueta(self.header, "SISTEMA DE TIENDA DE VIDEOJUEGOS", bg=ACENTO, fg="#FFFFFF", font=("Segoe UI", 12, "bold")).pack(side="left")
        else:
            boton(self.header, "Inicio", self._mostrar_home).pack(side="left", padx=(0, 10))
            
            if seccion == "usuarios":
                boton(self.header, "Productos", self._mostrar_productos).pack(side="left")
                boton(self.header, "Ventas", self._mostrar_ventas).pack(side="left", padx=10)
                boton(self.header, "Reportes", self._mostrar_reportes).pack(side="left", padx=10)
            elif seccion == "productos":
                boton(self.header, "Ventas", self._mostrar_ventas).pack(side="left")
                if sesion_usuario.es_administrador():
                    boton(self.header, "Usuarios", self._mostrar_usuarios).pack(side="left")
                    boton(self.header, "Reportes", self._mostrar_reportes).pack(side="left", padx=10)
            elif seccion == "reportes":
                boton(self.header, "Productos", self._mostrar_productos).pack(side="left")
                boton(self.header, "Ventas", self._mostrar_ventas).pack(side="left", padx=10)
                boton(self.header, "Usuarios", self._mostrar_usuarios).pack(side="left", padx=10)
            elif seccion == "ventas":
                boton(self.header, "Productos", self._mostrar_productos).pack(side="left")
                if sesion_usuario.es_administrador():
                    boton(self.header, "Usuarios", self._mostrar_usuarios).pack(side="left", padx=10)
                    boton(self.header, "Reportes", self._mostrar_reportes).pack(side="left", padx=10)

        boton(self.header, "Salir", self.on_logout, color="#D9534F").pack(side="right")
        etiqueta(self.header, self.usuario.nombre_usuario, bg=ACENTO, fg="#FFFFFF").pack(side="right", padx=15)

    def _limpiar_contenido(self):
        for widget in self._contenido.winfo_children():
            widget.destroy()

    def _mostrar_home(self):
        self._actualizar_header()
        self._limpiar_contenido()

        contenido = tk.Frame(self._contenido, bg=FONDO, padx=40, pady=35)
        contenido.pack(fill="both", expand=True)

        titulo(contenido, "Menú principal").pack(anchor="w", pady=(0, 10))
        etiqueta(contenido, f"Bienvenido, {self.usuario.nombre_completo}", fg=TEXTO).pack(anchor="w", pady=(0, 30))

        tarjetas = tk.Frame(contenido, bg=FONDO)
        tarjetas.pack(fill="both", expand=True)

        self._crear_tarjeta(
            tarjetas, "Productos",
            "Gestión de productos",
            0, 0, self._mostrar_productos
        )

        self._crear_tarjeta(
            tarjetas, "Ventas",
            "Gestión de ventas",
            0, 1, self._mostrar_ventas
        )

        if sesion_usuario.es_administrador():
            self._crear_tarjeta(
                tarjetas, "Usuarios",
                "Gestión de usuarios",
                1, 0, self._mostrar_usuarios
            )

            self._crear_tarjeta(
                tarjetas, "Reportes",
                "Consulta de reportes",
                1, 1, self._mostrar_reportes
            )

    def _crear_tarjeta(
        self, parent, nombre, descripcion,
        fila, columna, comando=None
    ):
        tarjeta = tk.Frame(
            parent, bg=FONDO_PANEL, padx=25,
            pady=25, highlightbackground=BORDE,
            highlightthickness=1,
            cursor="hand2" if comando else "arrow"
        )

        tarjeta.grid(
            row=fila, column=columna,
            padx=12, pady=12,
            sticky="nsew"
        )

        etiqueta(tarjeta, nombre, bg=FONDO_PANEL, font=("Segoe UI", 13, "bold")).pack(anchor="w", pady=(0, 8))
        etiqueta(tarjeta, descripcion, bg=FONDO_PANEL, fg=TEXTO).pack(anchor="w")

        if comando:
            tarjeta.bind(
                "<Button-1>",
                lambda e: comando()
            )

            for widget in tarjeta.winfo_children():
                widget.bind(
                    "<Button-1>",
                    lambda e: comando()
                )

        parent.grid_columnconfigure(0, weight=1)
        parent.grid_columnconfigure(1, weight=1)
        parent.grid_rowconfigure(0, weight=1)
        parent.grid_rowconfigure(1, weight=1)

    def _mostrar_usuarios(self):
        if not sesion_usuario.tiene_acceso("usuarios"):
            return
        self._actualizar_header("usuarios")
        self._limpiar_contenido()

        pantalla = PantallaUsuarios(self._contenido)
        pantalla.pack(fill="both", expand=True)

    def _mostrar_productos(self):
        if not sesion_usuario.tiene_acceso("productos"):
            return
        self._actualizar_header("productos")
        self._limpiar_contenido()

        pantalla = PantallaProductos(self._contenido)
        pantalla.pack(fill="both", expand=True)
        
    def _mostrar_ventas(self):
        if not sesion_usuario.tiene_acceso("ventas"):
            return
        self._actualizar_header("ventas")
        self._limpiar_contenido()

        pantalla = PantallaVentas(self._contenido)
        pantalla.pack(fill="both", expand=True)
        
    def _mostrar_reportes(self):
        if not sesion_usuario.es_administrador():
            return
        self._actualizar_header("reportes")
        self._limpiar_contenido()

        pantalla = PantallaReportes(self._contenido)
        pantalla.pack(fill="both", expand=True)