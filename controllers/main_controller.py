
from controllers.base_controller import BaseController


class MainController(BaseController):

    def __init__(self, model, view):
        super().__init__(model, view)
        self.configurar_ventana()

    def configurar_ventana(self):
        self.view.parent.title(
            "SportClub - Sistema de Gestión Deportiva"
        )
