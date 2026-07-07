import customtkinter as ctk
from src.core.engine import UIStateMachine
from src.gui.ventana_principal import VentanaPrincipal


def main():
    # Asegurar el tema oscuro nativo de CustomTkinter
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    # Instanciar el Core y pasarlo a la GUI (Inyección de dependencias)
    engine = UIStateMachine()
    app = VentanaPrincipal(engine)

    # Iniciar loop de ejecución de la UI
    app.mainloop()


if __name__ == "__main__":
    main()