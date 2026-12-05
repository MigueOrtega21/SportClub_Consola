def obtener_todos(conexion, nombre_tabla):
    cursor = conexion.cursor(dictionary=True)

    try:
        cursor.execute(f"SELECT * FROM `{nombre_tabla}`")
        return cursor.fetchall()

    finally:
        cursor.close()


def obtener_claves_primarias(conexion, nombre_tabla):
    cursor = conexion.cursor(dictionary=True)

    try:
        cursor.execute(f"DESCRIBE `{nombre_tabla}`")

        columnas = cursor.fetchall()

        return [
            columna["Field"]
            for columna in columnas
            if columna["Key"] == "PRI"
        ]

    finally:
        cursor.close()


def buscar_por_clave(conexion, nombre_tabla, valores):
    claves = obtener_claves_primarias(conexion, nombre_tabla)

    if not claves or len(claves) != len(valores):
        return None

    condiciones = " AND ".join(
        f"`{clave}` = %s" for clave in claves
    )

    consulta = f"SELECT * FROM `{nombre_tabla}` WHERE {condiciones}"

    cursor = conexion.cursor(dictionary=True)

    try:
        cursor.execute(consulta, valores)
        return cursor.fetchone()

    finally:
        cursor.close()