import tkinter as tk
from tkinter import ttk, messagebox

from menus.ui.elementos_visuales import (FONDO, FONDO_PANEL, PELIGRO, FUENTE_LABEL, FONDO_BOTON_AGG, FONDO_BOTON_EDIT, entrada, etiqueta, boton, titulo, tabla_base)

from utilidades import sesion_usuario
from servicios import usuarios_servicio as us
from modelos.usuario import Usuario

class PantallaUsuarios(tk.Frame):

    def __init__(self, parent):
        super().__init__(parent, bg=FONDO)

        self._construir()
        self.cargar()

    def _construir(self):
        barra = tk.Frame(self, bg=FONDO, pady=12)
        barra.pack(fill="x", padx=20)

        titulo(barra, "Mantenimiento de usuarios").pack(side="left")

        boton(barra, "Agregar usuario", self.agregar_usuario, color=FONDO_BOTON_AGG).pack(side="right")

        cont = tk.Frame(self, bg=FONDO)
        cont.pack(fill="both", expand=True, padx=20, pady=(0, 8))

        columnas = ("id", "nombre_completo", "nombre_usuario", "rol")

        encabezados = ("ID", "Nombre completo", "Nombre de usuario", "Rol")

        contenedor_tabla, self._tabla = tabla_base(cont, columnas, encabezados)

        self._tabla.column("id", width=50, anchor="center")
        self._tabla.column("nombre_completo", width=210, anchor="w")
        self._tabla.column("nombre_usuario", width=180, anchor="w")
        self._tabla.column("rol", width=120, anchor="center")

        self._tabla.tag_configure("yo", foreground="#168C91")

        contenedor_tabla.pack(fill="both", expand=True)

        acc = tk.Frame(self, bg=FONDO)
        acc.pack(fill="x", padx=20, pady=(0, 14))

        self._lbl = etiqueta(acc, "", bg=FONDO)
        self._lbl.pack(side="left")

        boton(acc, "Eliminar", self._eliminar, color=PELIGRO).pack(side="right", padx=(8, 0))
        boton(acc, "Editar", self._editar, color=FONDO_BOTON_EDIT).pack(side="right")

    def cargar(self):
        for fila in self._tabla.get_children():
            self._tabla.delete(fila)

        usuarios = us.leer_todos()

        for u in usuarios:
            es_yo = sesion_usuario.es_usuario_actual(u.id)

            nombre = u.nombre_completo

            if es_yo:
                nombre += " (usuario conectado)"

            self._tabla.insert(
                "", "end", iid=str(u.id),
                values=(
                    u.id,
                    nombre,
                    u.nombre_usuario,
                    u.rol
                ),
                tags=("yo",) if es_yo else ()
            )

        self._lbl.config(text=f"{len(usuarios)} registros")

    def _get_id_seleccionado(self) -> int | None:
        seleccion = self._tabla.selection()

        if not seleccion:
            messagebox.showwarning(
                "Selección",
                "Seleccione un usuario",
                parent=self
            )
            return None

        uid = int(seleccion[0])

        if sesion_usuario.es_usuario_actual(uid):
            messagebox.showinfo(
                "Selección",
                "No está permitido modificar o eliminar al usuario conectado",
                parent=self
            )
            return None
        return uid

    def agregar_usuario(self):
        FormularioUsuario(
            self.winfo_toplevel(),
            usuario=None,
            on_guardar=lambda _: self.cargar()
        )

    def _eliminar(self):
        uid = self._get_id_seleccionado()

        if uid is None:
            return
        try:
            usuario = us.leer_por_id(uid)

            confirmar = messagebox.askyesno(
                "Confirmar eliminación",
                f"Desea eliminar al usuario {usuario.nombre_usuario}?",
                parent=self
            )

            if confirmar:
                us.eliminar(uid)
                self.cargar()

                messagebox.showinfo(
                    "Usuarios",
                    "Usuario eliminado correctamente",
                    parent=self
                )

        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)

    def _editar(self):
        uid = self._get_id_seleccionado()

        if uid is None:
            return
        try:
            usuario = us.leer_por_id(uid)

        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)
            return

        FormularioUsuario(
            self.winfo_toplevel(),
            usuario=usuario,
            on_guardar=lambda _: self.cargar()
        )

class FormularioUsuario(tk.Toplevel):
    def __init__(self, parent, usuario: Usuario | None = None, on_guardar=None):
        super().__init__(parent)

        self.title("Editar usuario" if usuario else "Agregar usuario")
        self.configure(bg=FONDO)
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()

        self._usuario = usuario
        self._on_guardar = on_guardar

        self._nombre_completo = tk.StringVar(
            value=usuario.nombre_completo if usuario else ""
        )

        self._nombre_usuario = tk.StringVar(
            value=usuario.nombre_usuario if usuario else ""
        )

        self._password = tk.StringVar(
            value=usuario.password if usuario else ""
        )

        self._rol = tk.StringVar(
            value=usuario.rol if usuario else ""
        )

        self._construir()

    def _construir(self):
        titulo(self, "Editar usuario" if self._usuario else "Agregar usuario").pack(pady=(24, 4))

        frame = tk.Frame(self, bg=FONDO_PANEL)
        frame.pack(padx=24, pady=8, fill="x")

        campos = [
            ("Nombre completo", self._nombre_completo, {}),
            ("Nombre de usuario", self._nombre_usuario, {}),
            ("Contraseña", self._password, {})
        ]

        for texto, variable, extra in campos:
            etiqueta(frame, texto, bg=FONDO_PANEL).pack(anchor="w", pady=(8, 2))
            entrada(frame, variable, width=36, **extra).pack(fill="x", ipady=6)

        etiqueta(frame, "Rol", bg=FONDO_PANEL).pack(anchor="w", pady=(8, 2))

        ttk.Combobox(
            frame, textvariable=self._rol, values=list(Usuario.TIPOS_ROLES),
            state="readonly", width=34
        ).pack(fill="x", ipady=4)

        self._msg = tk.Label(
            self, text="", bg=FONDO, fg=PELIGRO,
            font=FUENTE_LABEL, wraplength=320
        )

        self._msg.pack(pady=(6, 0))

        botones = tk.Frame(self, bg=FONDO)
        botones.pack(pady=(8, 24), padx=24, fill="x")

        boton(botones, "Cancelar", self.destroy, color=PELIGRO).pack(side="left")
        boton(botones, "Guardar", self._guardar, color=FONDO_BOTON_EDIT).pack(side="right")

    def _guardar(self):
        try:
            if self._usuario is None:
                us.crear(
                    self._nombre_completo.get(),
                    self._nombre_usuario.get(),
                    self._password.get(),
                    self._rol.get()
                )
            else:
                us.modificar(
                    self._usuario.id,
                    self._nombre_completo.get(),
                    self._nombre_usuario.get(),
                    self._password.get(),
                    self._rol.get()
                )
            if self._on_guardar:
                self._on_guardar(self._usuario)
            messagebox.showinfo(
                "Usuarios",
                "Usuario guardado correctamente",
                parent=self
            )
            self.destroy()
        except Exception as e:
            self._msg.config(text=str(e))
