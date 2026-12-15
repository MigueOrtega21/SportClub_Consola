
class AuditoriaModel:

    def __init__(self, conexion):
        self.conexion = conexion

    def obtener_registros(self):
        cursor = self.conexion.cursor(dictionary=True)

        try:
            cursor.execute("""
                SELECT
                    idAuditoria,
                    usuario,
                    accion,
                    tablaAfectada,
                    fecha,
                    descripcion
                FROM auditoria
                ORDER BY idAuditoria DESC
            """)

            return cursor.fetchall()

        finally:
            cursor.close()
