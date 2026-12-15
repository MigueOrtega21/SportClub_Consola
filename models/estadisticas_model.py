
class EstadisticasModel:

    def __init__(self, conexion):
        self.conexion = conexion

    def contar_registros(self):

        tablas = [
            "arbitro",
            "asistenciaentrenamiento",
            "competicion",
            "disciplinadeportiva",
            "entrenador",
            "entrenadorequipo",
            "entrenamiento"
        ]

        cursor = self.conexion.cursor()

        try:
            resultados = {}

            for tabla in tablas:
                cursor.execute(f"SELECT COUNT(*) FROM `{tabla}`")
                resultados[tabla] = cursor.fetchone()[0]

            return resultados

        finally:
            cursor.close()

    def entrenamientos_por_disciplina(self):

        cursor = self.conexion.cursor()

        try:
            cursor.execute("""
                SELECT d.nombre, COUNT(e.idEntrenamiento)
                FROM disciplinadeportiva d
                LEFT JOIN entrenamiento e
                    ON d.idDisciplina = e.idDisciplina
                GROUP BY d.idDisciplina, d.nombre
                ORDER BY d.nombre
            """)

            return cursor.fetchall()

        finally:
            cursor.close()
