
from datetime import date, time

from controllers.base_controller import BaseController
from models.entrenamiento_model import EntrenamientoModel

from utils.reportes import (
    exportar_pdf_entrenamiento,
    exportar_excel_entrenamientos
)


class EntrenamientoController(BaseController):

    def __init__(self, conexion, view):
        self.model = EntrenamientoModel(conexion)
        super().__init__(self.model, view)

        self.conexion = conexion

        self.view.btn_registrar.config(
            command=self.registrar
        )

        self.view.btn_registrar_maestro_detalle.config(
            command=self.registrar_maestro_detalle
        )

        self.view.btn_agregar_participante.config(
            command=self.agregar_participante
        )

        self.view.btn_quitar_participante.config(
            command=self.quitar_participante
        )

        self.view.btn_consultar_fechas.config(
            command=self.consultar_por_fechas
        )

        self.view.btn_generar_pdf.config(
            command=self.generar_pdf
        )

        self.view.btn_exportar_excel.config(
            command=self.exportar_excel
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
                "Todos los campos del entrenamiento son obligatorios."
            )

        if not datos["idDisciplina"].isdigit():
            raise ValueError(
                "El ID de la disciplina debe ser numérico."
            )

        if not datos["idEntrenador"].isdigit():
            raise ValueError(
                "El ID del entrenador debe ser numérico."
            )

        try:
            date.fromisoformat(datos["fecha"])
        except ValueError:
            raise ValueError(
                "La fecha debe tener el formato AAAA-MM-DD."
            )

        try:
            time.fromisoformat(datos["hora"])
        except ValueError:
            raise ValueError(
                "La hora debe tener el formato HH:MM o HH:MM:SS."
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
                        registro["idEntrenamiento"],
                        registro["idDisciplina"],
                        registro["idEntrenador"],
                        registro["fecha"],
                        registro["hora"],
                        registro["lugar"]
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
                "Entrenamiento registrado correctamente."
            )

        except Exception as error:
            self.mostrar_error(error)

    def agregar_participante(self):
        documento = self.view.campo_documento.get().strip()
        nombre = self.view.campo_nombre.get().strip()
        estado = self.view.campo_estado.get().strip()

        if not documento or not nombre or not estado:
            self.mostrar_error(
                "Complete documento, nombre y estado."
            )
            return

        for elemento in self.view.tabla_participantes.get_children():
            valores = self.view.tabla_participantes.item(
                elemento, "values"
            )

            if valores[0] == documento:
                self.mostrar_error(
                    "Ese participante ya fue agregado."
                )
                return

        self.view.tabla_participantes.insert(
            "",
            "end",
            values=(documento, nombre, estado)
        )

        self.view.campo_documento.delete(0, "end")
        self.view.campo_nombre.delete(0, "end")
        self.view.campo_estado.set("")

    def quitar_participante(self):
        seleccion = self.view.tabla_participantes.selection()

        if not seleccion:
            self.mostrar_error(
                "Seleccione un participante."
            )
            return

        for elemento in seleccion:
            self.view.tabla_participantes.delete(elemento)

    def obtener_participantes(self):
        participantes = []

        for elemento in self.view.tabla_participantes.get_children():
            valores = self.view.tabla_participantes.item(
                elemento, "values"
            )

            participantes.append({
                "documentoParticipante": valores[0],
                "nombreParticipante": valores[1],
                "estado": valores[2]
            })

        return participantes

    def registrar_maestro_detalle(self):
        try:
            datos = self.obtener_datos()
            self.validar_datos(datos)

            participantes = self.obtener_participantes()

            if not participantes:
                raise ValueError(
                    "Agregue al menos un participante."
                )

            id_entrenamiento = self.model.registrar_con_asistencias(
                datos, participantes
            )

            self.cargar_datos()
            self.limpiar()

            self.mostrar_mensaje(
                f"Entrenamiento y participantes registrados. "
                f"ID: {id_entrenamiento}"
            )

        except Exception as error:
            self.mostrar_error(error)

    def consultar_por_fechas(self):
        try:
            inicio = self.view.fecha_inicio.get().strip()
            fin = self.view.fecha_fin.get().strip()

            fecha_inicio = date.fromisoformat(inicio)
            fecha_fin = date.fromisoformat(fin)

            if fecha_inicio > fecha_fin:
                raise ValueError(
                    "La fecha inicial no puede ser posterior a la fecha final."
                )

            registros = self.model.consultar_por_fechas(
                inicio, fin
            )

            for elemento in self.view.tabla_consultas.get_children():
                self.view.tabla_consultas.delete(elemento)

            for registro in registros:
                self.view.tabla_consultas.insert(
                    "",
                    "end",
                    values=(
                        registro["idEntrenamiento"],
                        registro["fecha"],
                        registro["hora"],
                        registro["lugar"] or "",
                        registro["idDisciplina"],
                        registro["idEntrenador"],
                        registro["documentoParticipante"] or "Sin participantes",
                        registro["nombreParticipante"] or "Sin participantes",
                        registro["estado"] or "Sin asistencia"
                    )
                )

            if registros:
                self.mostrar_mensaje(
                    f"Consulta realizada correctamente. "
                    f"Se encontraron {len(registros)} registros."
                )
            else:
                self.mostrar_mensaje(
                    "No se encontraron entrenamientos en ese rango de fechas."
                )

        except ValueError as error:
            self.mostrar_error(
                f"Verifique las fechas. {error}"
            )

        except Exception as error:
            self.mostrar_error(error)

    def generar_pdf(self):
        try:
            seleccion = self.view.tabla.selection()

            if not seleccion:
                raise ValueError(
                    "Seleccione un entrenamiento de la tabla principal."
                )

            valores = self.view.tabla.item(
                seleccion[0], "values"
            )

            id_entrenamiento = int(valores[0])

            exportar_pdf_entrenamiento(
                self.conexion,
                id_entrenamiento
            )

        except Exception as error:
            self.mostrar_error(error)

    def exportar_excel(self):
        try:
            inicio = self.view.fecha_inicio.get().strip()
            fin = self.view.fecha_fin.get().strip()

            fecha_inicio = date.fromisoformat(inicio)
            fecha_fin = date.fromisoformat(fin)

            if fecha_inicio > fecha_fin:
                raise ValueError(
                    "La fecha inicial no puede ser posterior a la fecha final."
                )

            exportar_excel_entrenamientos(
                self.conexion,
                inicio,
                fin
            )

        except ValueError as error:
            self.mostrar_error(
                f"Verifique las fechas. {error}"
            )

        except Exception as error:
            self.mostrar_error(error)

    def seleccionar(self, evento=None):
        seleccion = self.view.tabla.selection()

        if not seleccion:
            return

        valores = self.view.tabla.item(
            seleccion[0], "values"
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
                    "Seleccione un entrenamiento."
                )

            valores = self.view.tabla.item(
                seleccion[0], "values"
            )

            datos = self.obtener_datos()
            self.validar_datos(datos)

            self.model.actualizar(
                datos, [valores[0]]
            )

            self.cargar_datos()
            self.limpiar()

            self.mostrar_mensaje(
                "Entrenamiento actualizado correctamente."
            )

        except Exception as error:
            self.mostrar_error(error)

    def eliminar(self):
        try:
            seleccion = self.view.tabla.selection()

            if not seleccion:
                raise ValueError(
                    "Seleccione un entrenamiento."
                )

            if not self.confirmar_eliminacion():
                return

            valores = self.view.tabla.item(
                seleccion[0], "values"
            )

            self.model.eliminar([valores[0]])

            self.cargar_datos()
            self.limpiar()

            self.mostrar_mensaje(
                "Entrenamiento eliminado correctamente."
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

        for elemento in self.view.tabla_participantes.get_children():
            self.view.tabla_participantes.delete(elemento)

        self.view.campo_documento.delete(0, "end")
        self.view.campo_nombre.delete(0, "end")
        self.view.campo_estado.set("")
