import mysql.connector

conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="SportClub",
    port=3306
)

cursor = conexion.cursor()

cursor.execute("""
    SELECT
        TABLE_NAME,
        COLUMN_NAME,
        CONSTRAINT_NAME,
        REFERENCED_TABLE_NAME,
        REFERENCED_COLUMN_NAME
    FROM information_schema.KEY_COLUMN_USAGE
    WHERE TABLE_SCHEMA = 'SportClub'
      AND TABLE_NAME IN (
          'entrenamiento',
          'asistenciaentrenamiento'
      )
      AND REFERENCED_TABLE_NAME IS NOT NULL
""")

for relacion in cursor.fetchall():
    print(relacion)

cursor.close()
conexion.close()