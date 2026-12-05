from models.disciplinadeportiva_model import DisciplinaDeportivaModel
from views.disciplinadeportiva_view import DisciplinaDeportivaView


class DisciplinaDeportivaController:

    def __init__(self, conexion):
        self.modelo = DisciplinaDeportivaModel(conexion)
        self.vista = DisciplinaDeportivaView()

    def ejecutar(self):
        while True:
            opcion = self.vista.mostrar_menu()

            if opcion == 1:
                registros = self.modelo.obtener_todos()
                self.vista.mostrar_registros(registros)

            elif opcion == 2:
                claves = self.modelo.obtener_claves_primarias()

                if not claves:
                    print("La tabla no tiene una clave primaria.")
                    continue

                valores = self.vista.solicitar_clave(claves)
                registro = self.modelo.buscar_por_clave(valores)
                self.vista.mostrar_registro(registro)

            elif opcion == 3:
                break