def nombre_seguro(nombre):
    return "`" + nombre.replace("`", "``") + "`"


def obtener_tablas(conexion):
    cursor = conexion.cursor()

    try:
        cursor.execute("SHOW TABLES")
        return [fila[0] for fila in cursor.fetchall()]
    finally:
        cursor.close()


def obtener_columnas(conexion, tabla):
    cursor = conexion.cursor()

    try:
        cursor.execute(f"DESCRIBE {nombre_seguro(tabla)}")
        return cursor.fetchall()
    finally:
        cursor.close()


def obtener_claves_primarias(columnas):
    return [
        columna[0]
        for columna in columnas
        if columna[3] == "PRI"
    ]


def mostrar_registros(conexion, tabla):
    cursor = conexion.cursor(dictionary=True)

    try:
        cursor.execute(f"SELECT * FROM {nombre_seguro(tabla)}")
        registros = cursor.fetchall()

        print(f"\n========== {tabla.upper()} ==========")

        if not registros:
            print("No hay registros disponibles.")
            return

        for numero, registro in enumerate(registros, start=1):
            print(f"\nREGISTRO {numero}")
            print("-" * 40)

            for campo, valor in registro.items():
                print(f"{campo}: {valor}")

        print("\nTotal de registros:", len(registros))

    except Exception as error:
        print("Error al mostrar registros:", error)

    finally:
        cursor.close()


def solicitar_identificador(columnas):
    claves = obtener_claves_primarias(columnas)

    if not claves:
        print("La tabla no tiene clave primaria.")
        return None

    valores = {}

    print("\nIdentifique el registro:")

    for clave in claves:
        valores[clave] = input(f"Ingrese {clave}: ")

    return valores


def buscar_por_clave(conexion, tabla, identificadores):
    condiciones = []
    valores = []

    for campo, valor in identificadores.items():
        condiciones.append(f"{nombre_seguro(campo)} = %s")
        valores.append(valor)

    consulta = (
        f"SELECT * FROM {nombre_seguro(tabla)} "
        f"WHERE {' AND '.join(condiciones)}"
    )

    cursor = conexion.cursor(dictionary=True)

    try:
        cursor.execute(consulta, tuple(valores))
        return cursor.fetchone()
    finally:
        cursor.close()


def imprimir_registro(registro):
    if not registro:
        print("\nNo se encontro el registro.")
        return

    print("\n========== INFORMACION DEL REGISTRO ==========")

    for campo, valor in registro.items():
        print(f"{campo}: {valor}")


def consultar_registro(conexion, tabla):
    columnas = obtener_columnas(conexion, tabla)
    identificadores = solicitar_identificador(columnas)

    if identificadores is None:
        return

    try:
        registro = buscar_por_clave(conexion, tabla, identificadores)
        imprimir_registro(registro)

    except Exception as error:
        print("Error al consultar:", error)


def registrar_registro(conexion, tabla):
    columnas = obtener_columnas(conexion, tabla)

    campos = []
    valores = []

    print(f"\n========== NUEVO REGISTRO: {tabla.upper()} ==========")

    try:
        for columna in columnas:
            nombre = columna[0]
            tipo = columna[1]
            permite_null = columna[2] == "YES"
            predeterminado = columna[4]
            extra = columna[5] or ""

            if "auto_increment" in extra.lower():
                continue

            if "generated" in extra.lower():
                continue

            obligatorio = not permite_null and predeterminado is None

            while True:
                respuesta = input(
                    f"{nombre} ({tipo})"
                    + (" [obligatorio]" if obligatorio else "")
                    + ": "
                )

                if respuesta == "":
                    if obligatorio:
                        print("Este campo es obligatorio.")
                        continue

                    if permite_null:
                        campos.append(nombre)
                        valores.append(None)

                    break

                campos.append(nombre)
                valores.append(respuesta)
                break

        if not campos:
            consulta = f"INSERT INTO {nombre_seguro(tabla)} () VALUES ()"
            parametros = ()
        else:
            nombres = ", ".join(nombre_seguro(campo) for campo in campos)
            marcadores = ", ".join(["%s"] * len(valores))

            consulta = (
                f"INSERT INTO {nombre_seguro(tabla)} "
                f"({nombres}) VALUES ({marcadores})"
            )

            parametros = tuple(valores)

        cursor = conexion.cursor()
        cursor.execute(consulta, parametros)
        conexion.commit()

        print("\nRegistro agregado correctamente.")

        if cursor.lastrowid:
            print("ID generado:", cursor.lastrowid)

        cursor.close()

    except Exception as error:
        conexion.rollback()
        print("Error al registrar:", error)


def actualizar_registro(conexion, tabla):
    columnas = obtener_columnas(conexion, tabla)
    claves = obtener_claves_primarias(columnas)

    identificadores = solicitar_identificador(columnas)

    if identificadores is None:
        return

    try:
        registro = buscar_por_clave(conexion, tabla, identificadores)

        if not registro:
            print("No se encontro el registro.")
            return

        imprimir_registro(registro)

        print("\nIngrese los nuevos valores.")
        print("Presione Enter para conservar el valor actual.")

        cambios = []
        valores = []

        for columna in columnas:
            nombre = columna[0]
            extra = columna[5] or ""

            if nombre in claves or "auto_increment" in extra.lower():
                continue

            if "generated" in extra.lower():
                continue

            actual = registro[nombre]
            nuevo = input(f"{nombre} (actual: {actual}): ")

            if nuevo != "":
                cambios.append(f"{nombre_seguro(nombre)} = %s")
                valores.append(nuevo)

        if not cambios:
            print("No se realizaron modificaciones.")
            return

        condiciones = []

        for campo in claves:
            condiciones.append(f"{nombre_seguro(campo)} = %s")
            valores.append(identificadores[campo])

        consulta = (
            f"UPDATE {nombre_seguro(tabla)} "
            f"SET {', '.join(cambios)} "
            f"WHERE {' AND '.join(condiciones)}"
        )

        cursor = conexion.cursor()
        cursor.execute(consulta, tuple(valores))
        conexion.commit()

        print("Registro actualizado correctamente.")
        cursor.close()

    except Exception as error:
        conexion.rollback()
        print("Error al actualizar:", error)


def eliminar_registro(conexion, tabla):
    columnas = obtener_columnas(conexion, tabla)
    identificadores = solicitar_identificador(columnas)

    if identificadores is None:
        return

    try:
        registro = buscar_por_clave(conexion, tabla, identificadores)

        if not registro:
            print("No se encontro el registro.")
            return

        imprimir_registro(registro)

        confirmacion = input("\n¿Desea eliminar este registro? (S/N): ")

        if confirmacion.upper() != "S":
            print("Eliminacion cancelada.")
            return

        condiciones = []
        valores = []

        for campo, valor in identificadores.items():
            condiciones.append(f"{nombre_seguro(campo)} = %s")
            valores.append(valor)

        consulta = (
            f"DELETE FROM {nombre_seguro(tabla)} "
            f"WHERE {' AND '.join(condiciones)}"
        )

        cursor = conexion.cursor()
        cursor.execute(consulta, tuple(valores))
        conexion.commit()

        print("Registro eliminado correctamente.")
        cursor.close()

    except Exception as error:
        conexion.rollback()
        print("Error al eliminar:", error)