
from controllers.base_controller import BaseController
from models.arbitro_model import ArbitroModel


class ArbitroController(BaseController):

    def __init__(self, conexion, view):
        self.model = ArbitroModel(conexion)
        super().__init__(self.model, view)

        self.configurar_botones()
        self.cargar_arbitros()

    def configurar_botones(self):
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
            self.seleccionar_arbitro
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

        if not datos["documento"].isdigit():
            self.view.mostrar_error(
                "Validación",
                "El documento debe contener solamente números."
            )
            return False

        if "@" not in datos["correo"] or "." not in datos["correo"]:
            self.view.mostrar_error(
                "Validación",
                "Ingresa un correo electrónico válido."
            )
            return False

        return True

    def cargar_arbitros(self):
        try:
            self.view.limpiar_tabla(self.view.tabla)

            registros = self.model.obtener_todos()

            for registro in registros:
                self.view.tabla.insert(
                    "",
                    "end",
                    values=(
                        registro["idArbitro"],
                        registro["nombre"],
                        registro["apellido"],
                        registro["documento"],
                        registro["telefono"],
                        registro["correo"]
                    )
                )

        except Exception as error:
            self.view.mostrar_error(
                "Error",
                f"No se pudieron cargar los árbitros: {error}"
            )

    def registrar(self):
        datos = self.obtener_datos()

        if not self.validar_datos(datos):
            return

        try:
            self.model.registrar(datos)

            self.view.mostrar_mensaje(
                "SportClub",
                "Árbitro registrado correctamente."
            )

            self.limpiar()
            self.cargar_arbitros()

        except Exception as error:
            self.view.mostrar_error(
                "Error al registrar",
                str(error)
            )

    def seleccionar_arbitro(self, evento=None):
        seleccion = self.view.tabla.selection()

        if not seleccion:
            return

        valores = self.view.tabla.item(
            seleccion[0],
            "values"
        )

        campos = [
            "nombre",
            "apellido",
            "documento",
            "telefono",
            "correo"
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
                "Selecciona un árbitro de la tabla."
            )
            return

        datos = self.obtener_datos()

        if not self.validar_datos(datos):
            return

        valores = self.view.tabla.item(
            seleccion[0],
            "values"
        )

        id_arbitro = valores[0]

        try:
            resultado = self.model.actualizar(
                datos,
                [id_arbitro]
            )

            if resultado:
                self.view.mostrar_mensaje(
                    "SportClub",
                    "Árbitro actualizado correctamente."
                )
            else:
                self.view.mostrar_mensaje(
                    "SportClub",
                    "No se realizaron cambios."
                )

            self.limpiar()
            self.cargar_arbitros()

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
                "Selecciona un árbitro de la tabla."
            )
            return

        if not self.view.confirmar_eliminacion():
            return

        valores = self.view.tabla.item(
            seleccion[0],
            "values"
        )

        id_arbitro = valores[0]

        try:
            self.model.eliminar([id_arbitro])

            self.view.mostrar_mensaje(
                "SportClub",
                "Árbitro eliminado correctamente."
            )

            self.limpiar()
            self.cargar_arbitros()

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
