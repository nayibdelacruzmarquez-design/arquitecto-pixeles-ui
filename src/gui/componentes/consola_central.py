import customtkinter as ctk
from src import config


class ConsolaCentral(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(
            master,
            fg_color=config.COLOR_PANEL,
            border_color="#334155",
            border_width=2
        )

        # El place con puros parámetros 'rel' se queda igual, está perfecto aquí
        self.place(relx=0.53, rely=0.45, relwidth=0.45, relheight=0.5, anchor="center")
        self.crear_elementos()

    def crear_elementos(self):
        # Título centrado horizontalmente de forma relativa
        titulo = ctk.CTkLabel(
            self,
            text="CONSOLA CENTRAL DE OPERACIONES",
            font=config.FONT_TITLE,
            text_color=config.COLOR_TEXT
        )
        titulo.place(relx=0.5, rely=0.1, anchor="center")

        # Cuadro de logs simulados
        self.txt_logs = ctk.CTkTextbox(
            self,
            font=config.FONT_CODE,
            fg_color="#0F172A",
            text_color=config.COLOR_SUCCESS,
            border_color="#1E293B",
            border_width=1
        )
        self.txt_logs.place(relx=0.5, rely=0.55, relwidth=0.9, relheight=0.7, anchor="center")
        self.inyectar_log_inicial()

    def inyectar_log_inicial(self):
        self.txt_logs.insert("0.0",
                             "SYSTEM STATUS REPORT:\n---------------------\n[OK] Kernel cargado correctamente.\n[OK] Encriptación de flujo inicializada.\n[READY] Esperando comandos de red...\n")
        self.txt_logs.configure(state="disabled")

    def agregar_log(self, mensaje: str):
        """Permite inyectar logs dinámicos desde otros componentes"""
        self.txt_logs.configure(state="normal")
        self.txt_logs.insert("end", f"\n{mensaje}")
        self.txt_logs.configure(state="disabled")
        self.txt_logs.see("end")