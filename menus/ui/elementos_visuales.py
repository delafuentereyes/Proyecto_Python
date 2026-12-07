import tkinter as tk
from tkinter import ttk

ENTRADA = "#F5F7F7"
TEXTO = "#303A40"
TEXTO_SUAVE = "#78858B"
BORDE = "#D5DEDF"
ACENTO = "#168C91"
FONDO_PANEL = "#EAF3F3"
FONDO = "#FFFFFF"
FONDO_BOTON = "#168C91"
FONDO_BOTON_AGG = "#57A12C"
FONDO_BOTON_EDIT = "#1E3AD8"
PELIGRO = "#D9534F"

FUENTE_LABEL = ("Segoe UI", 10)
FUENTE_TITULO = ("Segoe UI", 14, "bold")
FUENTE_BOTON = ("Segoe UI", 10, "bold")

# Campo de entrada de texto
def entrada(parent, variable, width=30, show=None):
    return tk.Entry(
        parent, textvariable=variable, width=width, show=show,
        bg=ENTRADA, fg=TEXTO, insertbackground=TEXTO, relief="flat",
        highlightthickness=1, highlightbackground=BORDE, highlightcolor=ACENTO,
        font=FUENTE_LABEL
    )

# Etiqueta de texto
def etiqueta(parent, texto, **kwargs): # **kwargs para recibir una cantidad variable de argumentos
    return tk.Label(
        parent, text=texto, bg=kwargs.pop("bg", FONDO),
        fg=kwargs.pop("fg", TEXTO), font=kwargs.pop("font", FUENTE_LABEL),
        **kwargs
    )

def titulo(parent, texto):
    return tk.Label(
        parent, text=texto,
        bg=FONDO, fg=TEXTO,
        font=FUENTE_TITULO
    )
    
def boton(parent, texto, comando, color=FONDO_BOTON):
    btn = tk.Button(
        parent, text=texto, command=comando, bg=color,
        fg="#FFFFFF", activebackground=color, activeforeground="#FFFFFF",
        font=FUENTE_BOTON, relief="flat", cursor="hand2", padx=12, pady=6
    )
    return btn

def tabla_base(parent, columnas, encabezados):
    # Contenedor donde se colocarán la tabla y el scrollbar
    contenedor = tk.Frame(parent, bg=FONDO)

    # Tabla con Treeview
    tabla = ttk.Treeview(
        contenedor, columns=columnas,
        show="headings"
    )

    # Recorrer las columnas y encabezados
    for columna, encabezado in zip(columnas, encabezados): # zip() permite recorrer dos colecciones simultáneamente
        tabla.heading(columna, text=encabezado)
        tabla.column(columna, anchor="center")

    scroll = ttk.Scrollbar(
        contenedor,
        orient="vertical",
        command=tabla.yview
    )

    tabla.configure(yscrollcommand=scroll.set)

    tabla.pack(side="left", fill="both", expand=True)
    scroll.pack(side="right", fill="y")

    return contenedor, tabla

def centrar_formulario(ventana: tk.Toplevel, parent: tk.Frame) -> None:
    ventana.update_idletasks()
    px = parent.winfo_rootx() + (parent.winfo_width() - ventana.winfo_width()) // 2
    py = parent.winfo_rooty() + (parent.winfo_height() - ventana.winfo_height()) // 2
    ventana.geometry(f"+{max(px,0)}+{max(py,0)}")