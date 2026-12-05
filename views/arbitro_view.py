from utils.validators import validar_opcion, validar_texto


class ArbitroView:

    def mostrar_menu(self):
        print("\n===================================")
        print("          MODULO ARBITRO")
        print("===================================")
        print("1. Mostrar todos los registros")
        print("2. Buscar registro por clave primaria")
        print("3. Volver al menu principal")
        print("===================================")

        return validar_opcion("Seleccione una opcion: ", 1, 3)

    def solicitar_clave(self, claves):
        valores = []

        for clave in claves:
            valor = validar_texto(f"Ingrese {clave}: ")
            valores.append(valor)

        return valores

    def mostrar_registros(self, registros):
        if not registros:
            print("\nNo hay registros disponibles.")
            return

        print("\n========== REGISTROS ==========")

        for registro in registros:
            for campo, valor in registro.items():
                print(f"{campo}: {valor}")
            print("--------------------------------")

    def mostrar_registro(self, registro):
        if registro is None:
            print("\nNo se encontró ningún registro.")
            return

        print("\n========== REGISTRO ==========")

        for campo, valor in registro.items():
            print(f"{campo}: {valor}")

        print("==============================")