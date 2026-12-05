from models.entrenador_model import EntrenadorModel
from views.entrenador_view import EntrenadorView


class EntrenadorController:

    def __init__(self, conexion):
        self.modelo = EntrenadorModel(conexion)
        self.vista = EntrenadorView()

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