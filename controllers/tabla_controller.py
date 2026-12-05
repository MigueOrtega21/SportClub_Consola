from operaciones import mostrar_registros, buscar_registro


class TablaController:

    def __init__(self, conexion, tabla):
        self.conexion = conexion
        self.tabla = tabla

    def iniciar(self):

        while True:

            print(f"\n========== {self.tabla.upper()} ==========")
            print("1. Mostrar todos los registros")
            print("2. Buscar un registro")
            print("3. Volver al menu principal")

            opcion = input("\nSeleccione una opcion: ")

            if opcion == "1":

                mostrar_registros(
                    self.conexion,
                    self.tabla
                )

            elif opcion == "2":

                buscar_registro(
                    self.conexion,
                    self.tabla
                )

            elif opcion == "3":
                break

            else:
                print("Opcion no valida.")