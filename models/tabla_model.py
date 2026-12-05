class TablaModel:

    def __init__(self, conexion):
        self.conexion = conexion

    def obtener_tablas(self):

        cursor = self.conexion.cursor()

        try:
            cursor.execute("SHOW TABLES")
            tablas = [fila[0] for fila in cursor.fetchall()]

            return tablas[:7]

        except Exception as error:
            print(f"Error al obtener tablas: {error}")
            return []

        finally:
            cursor.close()

    def obtener_registros(self, tabla):

        cursor = self.conexion.cursor(dictionary=True)

        try:
            consulta = f"SELECT * FROM `{tabla}`"
            cursor.execute(consulta)

            return cursor.fetchall()

        except Exception as error:
            print(f"Error al consultar registros: {error}")
            return []

        finally:
            cursor.close()

    def obtener_columnas(self, tabla):

        cursor = self.conexion.cursor()

        try:
            cursor.execute(f"DESCRIBE `{tabla}`")
            return cursor.fetchall()

        except Exception as error:
            print(f"Error al obtener columnas: {error}")
            return []

        finally:
            cursor.close()

    def buscar_registro(self, tabla, valores):

        cursor = self.conexion.cursor(dictionary=True)

        try:
            columnas = self.obtener_columnas(tabla)

            claves = [
                columna[0]
                for columna in columnas
                if columna[3] == "PRI"
            ]

            if not claves:
                print("La tabla no tiene llave primaria.")
                return None

            if len(claves) != len(valores):
                print("Cantidad de valores incorrecta.")
                return None

            condiciones = " AND ".join(
                f"`{clave}` = %s" for clave in claves
            )

            consulta = (
                f"SELECT * FROM `{tabla}` WHERE {condiciones}"
            )

            cursor.execute(consulta, valores)

            return cursor.fetchone()

        except Exception as error:
            print(f"Error al buscar registro: {error}")
            return None

        finally:
            cursor.close()