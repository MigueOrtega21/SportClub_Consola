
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


def insertar_registro(conexion, nombre_tabla, datos):
    cursor = conexion.cursor()

    try:
        columnas = ", ".join(f"`{campo}`" for campo in datos)
        marcadores = ", ".join(["%s"] * len(datos))

        consulta = (
            f"INSERT INTO `{nombre_tabla}` "
            f"({columnas}) VALUES ({marcadores})"
        )

        cursor.execute(consulta, list(datos.values()))
        conexion.commit()

        return cursor.lastrowid

    except Exception:
        conexion.rollback()
        raise

    finally:
        cursor.close()


def actualizar_registro(conexion, nombre_tabla, datos, valores_clave):
    claves = obtener_claves_primarias(conexion, nombre_tabla)

    if not claves or len(claves) != len(valores_clave):
        raise ValueError("Llaves primarias incorrectas.")

    campos = ", ".join(
        f"`{campo}` = %s" for campo in datos
    )

    condiciones = " AND ".join(
        f"`{clave}` = %s" for clave in claves
    )

    consulta = (
        f"UPDATE `{nombre_tabla}` SET {campos} "
        f"WHERE {condiciones}"
    )

    cursor = conexion.cursor()

    try:
        cursor.execute(
            consulta,
            list(datos.values()) + list(valores_clave)
        )

        conexion.commit()
        return cursor.rowcount

    except Exception:
        conexion.rollback()
        raise

    finally:
        cursor.close()


def eliminar_registro(conexion, nombre_tabla, valores_clave):
    claves = obtener_claves_primarias(conexion, nombre_tabla)

    if not claves or len(claves) != len(valores_clave):
        raise ValueError("Llaves primarias incorrectas.")

    condiciones = " AND ".join(
        f"`{clave}` = %s" for clave in claves
    )

    consulta = f"DELETE FROM `{nombre_tabla}` WHERE {condiciones}"

    cursor = conexion.cursor()

    try:
        cursor.execute(consulta, valores_clave)
        conexion.commit()
        return cursor.rowcount

    except Exception:
        conexion.rollback()
        raise

    finally:
        cursor.close()
