import mysql.connector
from mysql.connector import Error


class ConexionModel:

    def conectar(self):

        try:
            conexion = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="SportClub",
                port=3306
            )

            if conexion.is_connected():
                print("Conexion con SportClub exitosa.")
                return conexion

        except Error as error:
            print(f"Error de conexion: {error}")

        return None