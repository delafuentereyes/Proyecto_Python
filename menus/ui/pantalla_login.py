import tkinter as tk
from tkinter import messagebox

from menus.ui.elementos_visuales import (entrada, etiqueta, titulo, boton, FONDO, FONDO_PANEL, TEXTO)
from servicios import usuarios_servicio

class PantallaLogin(tk.Frame):
    def __init__(self, parent, on_login):
        super().__init__(parent, bg=FONDO)

        self.on_login = on_login

        self._nombre_usuario = tk.StringVar()
        self._password = tk.StringVar()

        self._construir()

    def _construir(self):
        panel = tk.Frame(self, bg=FONDO_PANEL, padx=40, pady=35)
        panel.place(relx=0.5, rely=0.5, anchor="center")

        titulo(panel, "INICIO DE SESIÓN").pack(pady=(0, 25))
        
        etiqueta(panel, "Nombre de usuario").pack(anchor="w")
        entrada(panel, self._nombre_usuario).pack(fill="x", pady=(5, 15))
        
        etiqueta(panel, "Contraseña").pack(anchor="w")
        entrada(panel, self._password, show="*").pack(fill="x", pady=(5, 20))

        boton(panel, "Iniciar sesión", self._iniciar_sesion).pack(fill="x")

    def _iniciar_sesion(self):
        try:
            usuario = usuarios_servicio.autenticar_login(
                self._nombre_usuario.get(),
                self._password.get()
            )
            self.on_login(usuario)

        except Exception as e:
            messagebox.showerror("Error de inicio de sesión", str(e))
