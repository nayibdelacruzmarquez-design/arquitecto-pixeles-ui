import customtkinter as ctk
from src import config


class BarraEstado(ctk.CTkFrame):
    def __init__(self, master):
        # Pasamos el height de 35px al constructor del Frame, no al place
        super().__init__(
            master,
            height=35,  # <-- AQUÍ
            fg_color=config.COLOR_PANEL_ALT,
            corner_radius=0
        )

        # El place ahora solo se encarga de la posición y el estiramiento horizontal
        self.place(x=0, rely=1.0, relwidth=1.0, anchor="sw")
        self.crear_elementos()

    def crear_elementos(self):
        self.lbl_status = ctk.CTkLabel(
            self,
            text="SISTEMA: EN LÍNEA // ENCRIPTACIÓN AES-256 ACTIVADA",
            font=config.FONT_CODE,
            text_color=config.COLOR_SUCCESS
        )
        self.lbl_status.place(x=20, y=5)