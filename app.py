from conexion import conectar
from menus import iniciar_menu


def main():

    print("\n========================================")
    print("           SISTEMA SPORTCLUB")
    print("========================================")

    conexion = conectar()

    if conexion is None:
        print("No fue posible conectar con la base de datos.")
        return

    try:
        iniciar_menu(conexion)

    except Exception as error:
        print("Error en la aplicacion:", error)

    finally:
        if conexion.is_connected():
            conexion.close()

        print("\nConexion con MySQL cerrada.")
        print("Aplicacion cerrada correctamente.")


if __name__ == "__main__":
    main()