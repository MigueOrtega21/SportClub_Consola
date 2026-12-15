
from controllers.base_controller import BaseController
from models.asistenciaentrenamiento_model import AsistenciaEntrenamientoModel


class AsistenciaEntrenamientoController(BaseController):

    def __init__(self, conexion, view):
        self.model = AsistenciaEntrenamientoModel(conexion)
        super().__init__(self.model, view)

        self.configurar_botones()
        self.cargar_asistencias()

    def configurar_botones(self):

        self.view.btn_registrar.config(command=self.registrar)
        self.view.btn_actualizar.config(command=self.actualizar)
        self.view.btn_eliminar.config(command=self.eliminar)
        self.view.btn_limpiar.config(command=self.limpiar)

        self.view.tabla.bind(
            "<<TreeviewSelect>>",
            self.seleccionar_asistencia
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

        if not datos["idEntrenamiento"].isdigit():
            self.view.mostrar_error(
                "Validación",
                "El ID del entrenamiento debe ser numérico."
            )
            return False

        return True

    def cargar_asistencias(self):

        try:
            self.view.limpiar_tabla(self.view.tabla)

            registros = self.model.obtener_todos()

            for registro in registros:
                self.view.tabla.insert(
                    "",
                    "end",
                    values=(
                        registro["idAsistencia"],
                        registro["idEntrenamiento"],
                        registro["documentoParticipante"],
                        registro["nombreParticipante"],
                        registro["estado"]
                    )
                )

        except Exception as error:
            self.view.mostrar_error(
                "Error",
                f"No se pudieron cargar las asistencias: {error}"
            )

    def registrar(self):

        datos = self.obtener_datos()

        if not self.validar_datos(datos):
            return

        try:
            self.model.registrar(datos)

            self.view.mostrar_mensaje(
                "SportClub",
                "Asistencia registrada correctamente."
            )

            self.limpiar()
            self.cargar_asistencias()

        except Exception as error:
            self.view.mostrar_error(
                "Error al registrar",
                str(error)
            )

    def seleccionar_asistencia(self, evento=None):

        seleccion = self.view.tabla.selection()

        if not seleccion:
            return

        valores = self.view.tabla.item(
            seleccion[0],
            "values"
        )

        campos = [
            "idEntrenamiento",
            "documentoParticipante",
            "nombreParticipante",
            "estado"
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
                "Selecciona una asistencia de la tabla."
            )
            return

        datos = self.obtener_datos()

        if not self.validar_datos(datos):
            return

        valores = self.view.tabla.item(
            seleccion[0],
            "values"
        )

        id_asistencia = valores[0]

        try:
            resultado = self.model.actualizar(
                datos,
                [id_asistencia]
            )

            if resultado:
                self.view.mostrar_mensaje(
                    "SportClub",
                    "Asistencia actualizada correctamente."
                )
            else:
                self.view.mostrar_mensaje(
                    "SportClub",
                    "No se realizaron cambios."
                )

            self.limpiar()
            self.cargar_asistencias()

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
                "Selecciona una asistencia de la tabla."
            )
            return

        if not self.view.confirmar_eliminacion():
            return

        valores = self.view.tabla.item(
            seleccion[0],
            "values"
        )

        id_asistencia = valores[0]

        try:
            self.model.eliminar([id_asistencia])

            self.view.mostrar_mensaje(
                "SportClub",
                "Asistencia eliminada correctamente."
            )

            self.limpiar()
            self.cargar_asistencias()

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
