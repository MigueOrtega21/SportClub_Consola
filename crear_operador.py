from conexion import conectar
from models.usuario_model import UsuarioModel

conexion = conectar()

if conexion:
    modelo = UsuarioModel(conexion)

    nombre = input("Nombre del operador: ")
    contrasena = input("Contraseña (mínimo 8 caracteres): ")

    modelo.crear_usuario(nombre, contrasena, "operador")

    print("Operador creado correctamente.")
    conexion.close()