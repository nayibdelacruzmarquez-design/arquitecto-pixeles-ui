"""
Motor de estado de la UI (Core) para el Centro de Mando.
Controla las interacciones dinámicas del sistema.
"""

class UIStateMachine:
    def __init__(self):
        self.panel_izquierdo_expandido = False
        self.modo_hacker_activo = False
        self.alerta_activa = False

    def toggle_panel_izquierdo(self) -> bool:
        """Cambia el estado de expansión del panel de monitoreo y retorna el nuevo estado."""
        self.panel_izquierdo_expandido = not self.panel_izquierdo_expandido
        return self.panel_izquierdo_expandido

    def activar_modo_hacker(self) -> bool:
        """Activa irreversiblemente el modo hacker si se presiona la combinación correcta."""
        self.modo_hacker_activo = True
        return self.modo_hacker_activo

    def disparar_alerta(self) -> str:
        """Retorna un mensaje de log crítico al activar la alerta."""
        self.alerta_activa = True
        return "[ALERTA] Brecha detectada en Sector 7. Desplegando contramedidas."