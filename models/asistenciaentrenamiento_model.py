from operaciones import obtener_todos, obtener_claves_primarias, buscar_por_clave


class AsistenciaEntrenamientoModel:

    def __init__(self, conexion):
        self.conexion = conexion
        self.tabla = "asistenciaentrenamiento"

    def obtener_todos(self):
        return obtener_todos(self.conexion, self.tabla)

    def obtener_claves_primarias(self):
        return obtener_claves_primarias(self.conexion, self.tabla)

    def buscar_por_clave(self, valores):
        return buscar_por_clave(self.conexion, self.tabla, valores)