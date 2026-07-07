import customtkinter as ctk
from src import config


class PanelMonitoreo(ctk.CTkFrame):
    def __init__(self, master, engine):
        # 1. Definimos las dimensiones base
        self.w_base = 256  # 1024 * 0.25
        self.h_base = 690  # ~90% de 768

        # 2. Pasamos las dimensiones al constructor de la clase base de CustomTkinter
        super().__init__(
            master,
            width=self.w_base,
            height=self.h_base,
            fg_color=config.COLOR_PANEL,
            border_color=config.COLOR_ACCENT,
            border_width=1
        )
        self.engine = engine
        self.x_base = 20
        self.y_base = 20

        # 3. El .place() ahora solo maneja las coordenadas de ubicación
        self.place(x=self.x_base, y=self.y_base)
        self.crear_elementos()

    def crear_elementos(self):
        # Título del panel
        titulo = ctk.CTkLabel(
            self,
            text="MONITOREO DE RED",
            font=config.FONT_TITLE,
            text_color=config.COLOR_ACCENT
        )
        titulo.place(x=15, y=15)

        # Indicadores de estado simulados
        self.lbl_status = ctk.CTkLabel(
            self,
            text="• Tráfico de Red: Normal\n• Firewall: Activo\n• Nodos IPv6: 142/142",
            font=config.FONT_BODY,
            text_color=config.COLOR_TEXT_MUTED,
            justify="left"
        )
        self.lbl_status.place(x=15, y=60)

        # Botón de interacción espacial para expandir el panel (Dimensión en el constructor)
        self.btn_expandir = ctk.CTkButton(
            self,
            text="EXPANDIR PANEL >>",
            font=config.FONT_CODE,
            fg_color=config.COLOR_ACCENT,
            hover_color="#0284C7",
            height=35,
            command=self.ejecutar_expansion
        )
        # El .place() lleva solo los parámetros relativos de centrado interno
        self.btn_expandir.place(relx=0.5, rely=0.93, relwidth=0.85, anchor="center")

    def ejecutar_expansion(self):
        """Alterna el tamaño del panel recalculando su ancho de forma dinámica"""
        expandido = self.engine.toggle_panel_izquierdo()

        if expandido:
            # Expandimos el ancho a 400px de forma inmediata
            self.place_configure(width=400)
            self.btn_expandir.configure(text="<< COLAPSAR PANEL")
            self.lbl_status.configure(
                text="• Tráfico de Red: Normal\n• Firewall: Activo\n• Nodos IPv6: 142/142\n\n[VISTA AMPLIADA]\n• Escaneo en segundo plano...\n• Latencia Promedio: 12ms")
        else:
            # Regresa a su tamaño original de la maqueta
            self.place_configure(width=self.w_base)
            self.btn_expandir.configure(text="EXPANDIR PANEL >>")
            self.lbl_status.configure(text="• Tráfico de Red: Normal\n• Firewall: Activo\n• Nodos IPv6: 142/142")