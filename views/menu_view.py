class MenuView:

    def mostrar_menu(self, tablas):

        print("\n====================================")
        print("           SISTEMA SPORTCLUB")
        print("====================================")

        for numero, tabla in enumerate(tablas, start=1):
            print(f"{numero}. {tabla}")

        print("0. Salir")

        try:
            opcion = int(input("\nSeleccione una tabla: "))
            return opcion

        except ValueError:
            print("\nDebe ingresar un numero.")
            return -1