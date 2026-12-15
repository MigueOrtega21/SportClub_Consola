
import mysql.connector

conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="SportClub",
    port=3306
)

cursor = conexion.cursor()

tablas = [
    "arbitro",
    "asistenciaentrenamiento",
    "competicion",
    "disciplinadeportiva",
    "entrenador",
    "entrenadorequipo",
    "entrenamiento"
]

for tabla in tablas:
    print("\n" + "=" * 60)
    print("TABLA:", tabla.upper())
    print("=" * 60)

    cursor.execute(f"DESCRIBE `{tabla}`")

    for columna in cursor.fetchall():
        print(columna)

cursor.close()
conexion.close()

print("\nREVISION TERMINADA")
