
from tkinter import messagebox
from models.auditoria_model import AuditoriaModel


class AuditoriaController:

    def __init__(self, conexion, vista):
        self.modelo = AuditoriaModel(conexion)
        self.vista = vista

        self.vista.btn_actualizar.config(
            command=self.cargar_registros
        )

        self.cargar_registros()

    def cargar_registros(self):

        try:
            registros = self.modelo.obtener_registros()

            for elemento in self.vista.tabla.get_children():
                self.vista.tabla.delete(elemento)

            for registro in registros:
                self.vista.tabla.insert(
                    "",
                    "end",
                    values=(
                        registro["idAuditoria"],
                        registro["usuario"],
                        registro["accion"],
                        registro["tablaAfectada"],
                        registro["fecha"],
                        registro["descripcion"]
                    )
                )

        except Exception as error:
            messagebox.showerror(
                "Error de auditoría",
                f"No se pudieron cargar los registros:\n{error}"
            )
