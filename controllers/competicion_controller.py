
from datetime import date

from controllers.base_controller import BaseController
from models.competicion_model import CompeticionModel


class CompeticionController(BaseController):

    def __init__(self, conexion, view):
        self.model = CompeticionModel(conexion)
        super().__init__(self.model, view)

        self.configurar_botones()
        self.cargar_competiciones()

    def configurar_botones(self):

        self.view.btn_registrar.config(command=self.registrar)
        self.view.btn_actualizar.config(command=self.actualizar)
        self.view.btn_eliminar.config(command=self.eliminar)
        self.view.btn_limpiar.config(command=self.limpiar)

        self.view.tabla.bind(
            "<<TreeviewSelect>>",
            self.seleccionar_competicion
        )

    def obtener_datos(self):

        return {
            campo: entrada.get().strip()
            for campo, entrada in self.view.campos.items()
        }

    def validar_datos(self, datos):

        if any(not valor for valor in datos.values()):
            self.view.mostrar_error(
                "Validación",
                "Todos los campos son obligatorios."
            )
            return False

        try:
            date.fromisoformat(datos["fecha"])
        except ValueError:
            self.view.mostrar_error(
                "Validación",
                "La fecha debe tener el formato AAAA-MM-DD."
            )
            return False

        if not datos["idDisciplina"].isdigit():
            self.view.mostrar_error(
                "Validación",
                "El ID de la disciplina debe ser numérico."
            )
            return False

        return True

    def cargar_competiciones(self):

        try:
            self.view.limpiar_tabla(self.view.tabla)

            registros = self.model.obtener_todos()

            for registro in registros:
                self.view.tabla.insert(
                    "",
                    "end",
                    values=(
                        registro["idCompeticion"],
                        registro["nombre"],
                        registro["fecha"],
                        registro["lugar"],
                        registro["idDisciplina"]
                    )
                )

        except Exception as error:
            self.view.mostrar_error(
                "Error",
                f"No se pudieron cargar las competiciones: {error}"
            )

    def registrar(self):

        datos = self.obtener_datos()

        if not self.validar_datos(datos):
            return

        try:
            self.model.registrar(datos)

            self.view.mostrar_mensaje(
                "SportClub",
                "Competición registrada correctamente."
            )

            self.limpiar()
            self.cargar_competiciones()

        except Exception as error:
            self.view.mostrar_error(
                "Error al registrar",
                str(error)
            )

    def seleccionar_competicion(self, evento=None):

        seleccion = self.view.tabla.selection()

        if not seleccion:
            return

        valores = self.view.tabla.item(
            seleccion[0],
            "values"
        )

        campos = [
            "nombre",
            "fecha",
            "lugar",
            "idDisciplina"
        ]

        for campo, valor in zip(campos, valores[1:]):

            entrada = self.view.campos[campo]
            entrada.delete(0, "end")
            entrada.insert(0, valor)

    def actualizar(self):

        seleccion = self.view.tabla.selection()

        if not seleccion:
            self.view.mostrar_error(
                "Selección",
                "Selecciona una competición de la tabla."
            )
            return

        datos = self.obtener_datos()

        if not self.validar_datos(datos):
            return

        valores = self.view.tabla.item(
            seleccion[0],
            "values"
        )

        id_competicion = valores[0]

        try:
            resultado = self.model.actualizar(
                datos,
                [id_competicion]
            )

            if resultado:
                self.view.mostrar_mensaje(
                    "SportClub",
                    "Competición actualizada correctamente."
                )
            else:
                self.view.mostrar_mensaje(
                    "SportClub",
                    "No se realizaron cambios."
                )

            self.limpiar()
            self.cargar_competiciones()

        except Exception as error:
            self.view.mostrar_error(
                "Error al actualizar",
                str(error)
            )

    def eliminar(self):

        seleccion = self.view.tabla.selection()

        if not seleccion:
            self.view.mostrar_error(
                "Selección",
                "Selecciona una competición de la tabla."
            )
            return

        if not self.view.confirmar_eliminacion():
            return

        valores = self.view.tabla.item(
            seleccion[0],
            "values"
        )

        id_competicion = valores[0]

        try:
            self.model.eliminar([id_competicion])

            self.view.mostrar_mensaje(
                "SportClub",
                "Competición eliminada correctamente."
            )

            self.limpiar()
            self.cargar_competiciones()

        except Exception as error:
            self.view.mostrar_error(
                "Error al eliminar",
                str(error)
            )

    def limpiar(self):

        for entrada in self.view.campos.values():
            entrada.delete(0, "end")

        seleccion = self.view.tabla.selection()

        if seleccion:
            self.view.tabla.selection_remove(*seleccion)
