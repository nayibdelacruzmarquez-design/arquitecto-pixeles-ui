import customtkinter as ctk
from src import config
from src.gui.componentes.panel_monitoreo import PanelMonitoreo
from src.gui.componentes.consola_central import ConsolaCentral
from src.gui.componentes.barra_estado import BarraEstado


class VentanaPrincipal(ctk.CTk):
    def __init__(self, engine):
        super().__init__()
        self.engine = engine

        # Configuración estricta de ventana fija
        self.title("El Arquitecto de Pixeles - Centro de Mando SSR")
        self.geometry(f"{config.VENTANA_ANCHO}x{config.VENTANA_ALTO}")
        self.resizable(False, False)
        self.configure(fg_color=config.COLOR_BG)

        # Dibujar e instanciar los componentes del canvas
        self.inicializar_layout()

        # Registrar el atajo de teclado para el logro secreto (Easter Egg)
        self.bind("<Control-Alt-h>", self.revelar_modo_hacker)

    def inicializar_layout(self):
        # Instanciar los paneles modulares
        self.panel_izq = PanelMonitoreo(self, self.engine)
        self.consola = ConsolaCentral(self)
        self.barra = BarraEstado(self)

        # ----------------------------------------------------
        # MANEJO DE SUPERPOSICIÓN (Z-INDEX CONCEPTUAL)
        # ----------------------------------------------------
        # Este botón se instancia DESPUÉS de la consola central, lo que lo dibuja
        # una capa por encima, creando un efecto flotante moderno sobre su esquina.
        self.btn_alerta = ctk.CTkButton(
            self,
            text="⚠️ DISPARAR ALERTA",
            font=config.FONT_CODE,
            fg_color=config.COLOR_ALERT,
            hover_color="#DC2626",
            height=28,
            corner_radius=6,
            command=self.activar_alerta_critica
        )
        # Lo posicionamos flotando exactamente arriba a la derecha de la consola
        self.btn_alerta.place(relx=0.75, rely=0.2, anchor="center")

        # ----------------------------------------------------
        # COMPONENTE OCULTO (Easter Egg - Coordenadas Negativas)
        # ----------------------------------------------------
        self.btn_hacker = ctk.CTkButton(
            self,
            text="💀 LOGRO DESBLOQUEADO: MODALIDAD HACKER SSR",
            fg_color=config.COLOR_PURPLE,
            text_color=config.COLOR_TEXT,
            font=config.FONT_CODE,
            height=40
        )
        # Totalmente fuera del rango visible del render inicial
        self.btn_hacker.place(x=-500, y=-100)

    def activar_alerta_critica(self):
        msg_alerta = self.engine.disparar_alerta()
        self.consola.agregar_log(msg_alerta)
        # Cambio visual estético instantáneo por alteración de estado
        self.btn_alerta.configure(text="❌ ALERTA EN CURSO", fg_color="#991B1B", state="disabled")

    def revelar_modo_hacker(self, event):
        """Mueve el botón oculto desde las coordenadas negativas al lienzo visible"""
        if not self.engine.modo_hacker_activo:
            self.engine.activar_modo_hacker()
            # Lo reposicionamos en coordenadas relativas válidas y visibles en el centro inferior
            self.btn_hacker.place_configure(relx=0.53, rely=0.8, relwidth=0.45, anchor="center")
            self.consola.agregar_log(
                "[LOGRO EXTRALIMITADO] Código Konami detectado. Modo Hacker inicializado con éxito.")