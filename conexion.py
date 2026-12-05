import mysql.connector
from mysql.connector import Error


def conectar():
    try:
        conexion = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="SportClub",
            port=3306
        )

        if conexion.is_connected():
            print("Conexión con SportClub establecida correctamente.")
            return conexion

    except Error as error:
        print("Error al conectar con MySQL:", error)
        return None