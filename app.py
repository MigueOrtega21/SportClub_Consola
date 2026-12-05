from conexion import conectar
from controllers.menu_controller import MenuController


def iniciar_aplicacion():
    conexion = conectar()

    if conexion is None:
        print("No se pudo conectar con la base de datos SportClub.")
        return

    try:
        sistema = MenuController(conexion)
        sistema.mostrar_menu()

    except Exception as error:
        print(f"Error al ejecutar el sistema: {error}")

    finally:
        if conexion.is_connected():
            conexion.close()
            print("Conexión con SportClub cerrada correctamente.")


if __name__ == "__main__":
    iniciar_aplicacion()