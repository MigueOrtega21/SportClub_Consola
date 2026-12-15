
class BaseController:

    def __init__(self, model, view):
        self.model = model
        self.view = view

    def mostrar_mensaje(self, mensaje):
        self.view.mostrar_mensaje(
            "SportClub",
            mensaje
        )

    def mostrar_error(self, error):
        self.view.mostrar_error(
            "Error",
            str(error)
        )

    def confirmar_eliminacion(self):
        return self.view.confirmar_eliminacion()
