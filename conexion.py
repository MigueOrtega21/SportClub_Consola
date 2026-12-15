
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
import os

RUTA_ENV = os.path.join(os.path.dirname(__file__), ".env")
load_dotenv(RUTA_ENV)


def conectar():
    try:
        conexion = mysql.connector.connect(
            host="127.0.0.1",
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_NAME", "sportclub"),
            port=int(os.getenv("DB_PORT", "3306")),
            connection_timeout=10
        )

        if conexion.is_connected():
            print("Conexión con SportClub establecida correctamente.")
            return conexion

    except Error as error:
        print("Error al conectar con MySQL:", error)
        return None
