from operaciones import (
    obtener_tablas,
    mostrar_registros,
    consultar_registro,
    registrar_registro,
    actualizar_registro,
    eliminar_registro
)


def iniciar_menu(conexion):

    while True:
        try:
            tablas = obtener_tablas(conexion)

            print("\n")
            print("=" * 45)
            print("             SISTEMA SPORTCLUB")
            print("=" * 45)

            if not tablas:
                print("No existen tablas en SportClub.")
                return

            for numero, tabla in enumerate(tablas, start=1):
                print(f"{numero}. {tabla}")

            print("0. Salir")
            print("=" * 45)

            opcion = input("\nSeleccione una tabla: ")

            if opcion == "0":
                break

            if not opcion.isdigit():
                print("Ingrese una opcion numerica.")
                continue

            numero = int(opcion)

            if numero < 1 or numero > len(tablas):
                print("La tabla seleccionada no existe.")
                continue

            tabla_seleccionada = tablas[numero - 1]

            menu_tabla(conexion, tabla_seleccionada)

        except Exception as error:
            print("Error en el menu principal:", error)
            break


def menu_tabla(conexion, tabla):

    while True:
        print("\n")
        print("=" * 45)
        print(f"             TABLA {tabla.upper()}")
        print("=" * 45)

        print("1. Mostrar todos los registros")
        print("2. Consultar un registro por ID")
        print("3. Registrar un nuevo registro")
        print("4. Actualizar un registro")
        print("5. Eliminar un registro")
        print("0. Volver al menu principal")

        opcion = input("\nSeleccione una opcion: ")

        if opcion == "1":
            mostrar_registros(conexion, tabla)

        elif opcion == "2":
            consultar_registro(conexion, tabla)

        elif opcion == "3":
            registrar_registro(conexion, tabla)

        elif opcion == "4":
            actualizar_registro(conexion, tabla)

        elif opcion == "5":
            eliminar_registro(conexion, tabla)

        elif opcion == "0":
            break

        else:
            print("Opcion incorrecta.")

        input("\nPresione Enter para continuar...")