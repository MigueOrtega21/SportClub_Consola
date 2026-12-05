from utils.validators import validar_opcion


def mostrar_menu_principal():
    print("\n======================================")
    print("           SISTEMA SPORTCLUB")
    print("======================================")
    print("1. Árbitro")
    print("2. Asistencia de entrenamiento")
    print("3. Competición")
    print("4. Disciplina deportiva")
    print("5. Entrenador")
    print("6. Entrenador equipo")
    print("7. Entrenamiento")
    print("8. Salir")
    print("======================================")


def seleccionar_opcion():
    return validar_opcion("Seleccione una opción: ", 1, 8)


def mostrar_menu_tabla(nombre_tabla):
    print(f"\n======================================")
    print(f"          MÓDULO {nombre_tabla.upper()}")
    print("======================================")
    print("1. Mostrar todos los registros")
    print("2. Buscar registro por clave primaria")
    print("3. Volver al menú principal")
    print("======================================")

    return validar_opcion("Seleccione una opción: ", 1, 3)