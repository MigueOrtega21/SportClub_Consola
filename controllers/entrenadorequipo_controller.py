
from controllers.base_controller import BaseController
from models.entrenadorequipo_model import EntrenadorEquipoModel


class EntrenadorEquipoController(BaseController):

    def __init__(self, conexion, view):
        self.model = EntrenadorEquipoModel(conexion)
        super().__init__(self.model, view)

        self.conexion = conexion

        self.view.btn_registrar.config(
            command=self.registrar
        )

        self.view.btn_actualizar.config(
            command=self.actualizar
        )

        self.view.btn_eliminar.config(
            command=self.eliminar
        )

        self.view.btn_limpiar.config(
            command=self.limpiar
        )

        self.view.tabla.bind(
            "<<TreeviewSelect>>",
            self.seleccionar
        )

        self.cargar_datos()

    def obtener_datos(self):
        return {
            clave: campo.get().strip()
            for clave, campo in self.view.campos.items()
        }

    def validar_datos(self, datos):
        if not all(datos.values()):
            raise ValueError(
                "Todos los campos son obligatorios."
            )

        if not datos["idEntrenador"].isdigit():
            raise ValueError(
                "El ID del entrenador debe ser numérico."
            )

    def cargar_datos(self):
        try:
            self.view.limpiar_tabla(self.view.tabla)

            registros = self.model.obtener_todos()

            for registro in registros:
                self.view.tabla.insert(
                    "",
                    "end",
                    values=(
                        registro["idEntrenadorEquipo"],
                        registro["idEntrenador"],
                        registro["nombreEquipo"],
                        registro["categoria"]
                    )
                )

        except Exception as error:
            self.mostrar_error(error)

    def registrar(self):
        try:
            datos = self.obtener_datos()
            self.validar_datos(datos)

            self.model.registrar(datos)

            self.cargar_datos()
            self.limpiar()

            self.mostrar_mensaje(
                "Entrenador de equipo registrado correctamente."
            )

        except Exception as error:
            self.mostrar_error(error)

    def seleccionar(self, evento=None):
        seleccion = self.view.tabla.selection()

        if not seleccion:
            return

        valores = self.view.tabla.item(
            seleccion[0],
            "values"
        )

        for indice, clave in enumerate(self.view.campos):
            self.view.campos[clave].delete(0, "end")
            self.view.campos[clave].insert(
                0, valores[indice + 1]
            )

    def actualizar(self):
        try:
            seleccion = self.view.tabla.selection()

            if not seleccion:
                raise ValueError(
                    "Seleccione un registro de la tabla."
                )

            valores = self.view.tabla.item(
                seleccion[0],
                "values"
            )

            datos = self.obtener_datos()
            self.validar_datos(datos)

            self.model.actualizar(
                datos,
                [valores[0]]
            )

            self.cargar_datos()
            self.limpiar()

            self.mostrar_mensaje(
                "Registro actualizado correctamente."
            )

        except Exception as error:
            self.mostrar_error(error)

    def eliminar(self):
        try:
            seleccion = self.view.tabla.selection()

            if not seleccion:
                raise ValueError(
                    "Seleccione un registro de la tabla."
                )

            if not self.confirmar_eliminacion():
                return

            valores = self.view.tabla.item(
                seleccion[0],
                "values"
            )

            self.model.eliminar([valores[0]])

            self.cargar_datos()
            self.limpiar()

            self.mostrar_mensaje(
                "Registro eliminado correctamente."
            )

        except Exception as error:
            self.mostrar_error(error)

    def limpiar(self):
        self.view.limpiar_campos(
            list(self.view.campos.values())
        )

        self.view.tabla.selection_remove(
            self.view.tabla.selection()
        )
