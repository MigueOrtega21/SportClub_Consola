class TablaView:

    def mostrar_menu(self, tabla):

        print("\n====================================")
        print(f"          TABLA: {tabla.upper()}")
        print("====================================")

        print("1. Mostrar todos los registros")
        print("2. Buscar un registro")
        print("3. Volver al menu principal")

        try:
            opcion = int(input("\nSeleccione una opcion: "))
            return opcion

        except ValueError:
            print("\nDebe ingresar un numero.")
            return -1

    def mostrar_registros(self, registros):

        if not registros:
            print("\nNo hay registros disponibles.")
            return

        print("\n========== REGISTROS ==========")

        for numero, registro in enumerate(registros, start=1):

            print(f"\nREGISTRO {numero}")

            for campo, valor in registro.items():
                print(f"{campo}: {valor}")

            print("--------------------------------")

    def mostrar_registro(self, registro):

        if registro is None:
            print("\nNo se encontro el registro.")
            return

        print("\n========== REGISTRO ENCONTRADO ==========")

        for campo, valor in registro.items():
            print(f"{campo}: {valor}")

        print("=========================================")