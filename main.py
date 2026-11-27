import tkinter as tk

from menus.ui.pantalla_login import PantallaLogin
from menus.ui.pantalla_home import PantallaHome
from utilidades import sesion_usuario

class AppTkinter(tk.Tk):

    def __init__(self):
        super().__init__()

        self.title("SISTEMA DE TIENDA DE VIDEOJUEGOS")
        self.geometry("1000x620")
        self.minsize(850, 520)

        self._actual: tk.Frame | None = None

        self.mostrar_login()

    def _mostrar(self, frame: tk.Frame):
        if self._actual is not None:
            self._actual.destroy()
        self._actual = frame
        frame.pack(fill="both", expand=True)

    def mostrar_login(self):
        sesion_usuario.cerrar()

        self._mostrar(
            PantallaLogin(self, on_login=self._al_iniciar_sesion)
        )

    def _al_iniciar_sesion(self, usuario):
        sesion_usuario.iniciar(usuario)

        self._mostrar(
            PantallaHome(
                self,
                on_logout=self.mostrar_login
            )
        )

if __name__ == "__main__":
    AppTkinter().mainloop()

    
