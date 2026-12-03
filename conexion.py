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
            print("Conexion con MySQL establecida correctamente.")
            return conexion

    except Error as error:
        print("Error de conexion con MySQL:", error)

    return None