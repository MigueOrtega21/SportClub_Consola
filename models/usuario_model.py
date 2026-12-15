
from utils.seguridad import generar_hash, verificar_contrasena


class UsuarioModel:

    def __init__(self, conexion):
        self.conexion = conexion

    def contar_usuarios(self):
        cursor = self.conexion.cursor()

        try:
            cursor.execute("SELECT COUNT(*) FROM usuarios")
            return cursor.fetchone()[0]
        finally:
            cursor.close()

    def crear_usuario(self, nombre_usuario, contrasena, rol):
        hash_contrasena, sal = generar_hash(contrasena)

        cursor = self.conexion.cursor()

        try:
            cursor.execute("""
                INSERT INTO usuarios
                (nombreUsuario, contrasenaHash, sal, rol)
                VALUES (%s, %s, %s, %s)
            """, (
                nombre_usuario,
                hash_contrasena,
                sal,
                rol
            ))

            self.conexion.commit()

        except Exception:
            self.conexion.rollback()
            raise

        finally:
            cursor.close()

    def autenticar(self, nombre_usuario, contrasena):
        cursor = self.conexion.cursor(dictionary=True)

        try:
            cursor.execute("""
                SELECT idUsuario, nombreUsuario,
                       contrasenaHash, sal, rol
                FROM usuarios
                WHERE nombreUsuario = %s
            """, (nombre_usuario,))

            usuario = cursor.fetchone()

            if not usuario:
                return None

            if verificar_contrasena(
                contrasena,
                usuario["contrasenaHash"],
                usuario["sal"]
            ):
                return usuario

            return None

        finally:
            cursor.close()
