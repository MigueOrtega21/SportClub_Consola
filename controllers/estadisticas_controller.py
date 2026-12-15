
from tkinter import messagebox

from models.estadisticas_model import EstadisticasModel


class EstadisticasController:

    def __init__(self, conexion, vista):

        self.modelo = EstadisticasModel(conexion)
        self.vista = vista

        self.vista.btn_actualizar.config(
            command=self.actualizar
        )

        self.actualizar()

    def actualizar(self):

        try:
            registros = self.modelo.contar_registros()
            disciplinas = self.modelo.entrenamientos_por_disciplina()

            self.vista.mostrar_graficos(
                registros,
                disciplinas
            )

        except Exception as error:
            messagebox.showerror(
                "Error de estadísticas",
                str(error)
            )
