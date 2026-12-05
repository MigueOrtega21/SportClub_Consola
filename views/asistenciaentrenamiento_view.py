from utils.validators import validar_opcion, validar_texto


class AsistenciaEntrenamientoView:

    def mostrar_menu(self):
        print("\n========== ASISTENCIA ENTRENAMIENTO ==========")
        print("1. Mostrar todos los registros")
        print("2. Buscar por clave primaria")
        print("3. Volver al menú principal")
        return validar_opcion("Seleccione una opción: ", 1, 3)

    def solicitar_clave(self, claves):
        return [validar_texto(f"Ingrese {clave}: ") for clave in claves]

    def mostrar_registros(self, registros):
        if not registros:
            print("No hay registros disponibles.")
            return

        for registro in registros:
            print("\n-----------------------------")
            for campo, valor in registro.items():
                print(f"{campo}: {valor}")

    def mostrar_registro(self, registro):
        if registro is None:
            print("No se encontró el registro.")
            return

        for campo, valor in registro.items():
            print(f"{campo}: {valor}")