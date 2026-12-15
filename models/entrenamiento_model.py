
from operaciones import (
    obtener_todos,
    obtener_claves_primarias,
    buscar_por_clave,
    insertar_registro,
    actualizar_registro,
    eliminar_registro
)


class EntrenamientoModel:

    def __init__(self, conexion):
        self.conexion = conexion
        self.tabla = "entrenamiento"

    def obtener_todos(self):
        return obtener_todos(self.conexion, self.tabla)

    def obtener_claves_primarias(self):
        return obtener_claves_primarias(self.conexion, self.tabla)

    def buscar_por_clave(self, valores):
        return buscar_por_clave(
            self.conexion, self.tabla, valores
        )

    def registrar(self, datos):
        return insertar_registro(
            self.conexion, self.tabla, datos
        )

    def registrar_con_asistencias(self, datos, participantes):
        cursor = self.conexion.cursor()

        try:
            cursor.execute("""
                INSERT INTO entrenamiento
                (idDisciplina, idEntrenador, fecha, hora, lugar)
                VALUES (%s, %s, %s, %s, %s)
            """, (
                datos["idDisciplina"],
                datos["idEntrenador"],
                datos["fecha"],
                datos["hora"],
                datos["lugar"]
            ))

            id_entrenamiento = cursor.lastrowid

            for participante in participantes:
                cursor.execute("""
                    INSERT INTO asistenciaentrenamiento
                    (
                        idEntrenamiento,
                        documentoParticipante,
                        nombreParticipante,
                        estado
                    )
                    VALUES (%s, %s, %s, %s)
                """, (
                    id_entrenamiento,
                    participante["documentoParticipante"],
                    participante["nombreParticipante"],
                    participante["estado"]
                ))

            self.conexion.commit()
            return id_entrenamiento

        except Exception:
            self.conexion.rollback()
            raise

        finally:
            cursor.close()

    def consultar_por_fechas(self, fecha_inicio, fecha_fin):
        cursor = self.conexion.cursor(dictionary=True)

        try:
            cursor.execute("""
                SELECT
                    e.idEntrenamiento,
                    e.fecha,
                    e.hora,
                    e.lugar,
                    e.idDisciplina,
                    e.idEntrenador,
                    a.documentoParticipante,
                    a.nombreParticipante,
                    a.estado
                FROM entrenamiento e
                LEFT JOIN asistenciaentrenamiento a
                    ON e.idEntrenamiento = a.idEntrenamiento
                WHERE e.fecha BETWEEN %s AND %s
                ORDER BY e.fecha, e.hora, e.idEntrenamiento
            """, (fecha_inicio, fecha_fin))

            return cursor.fetchall()

        finally:
            cursor.close()

    def actualizar(self, datos, valores_clave):
        return actualizar_registro(
            self.conexion, self.tabla, datos, valores_clave
        )

    def eliminar(self, valores_clave):
        return eliminar_registro(
            self.conexion, self.tabla, valores_clave
        )
