
import tkinter as tk
from tkinter import messagebox

from conexion import conectar
from views.login_view import LoginView
from views.main_view import MainView

from controllers.arbitro_controller import ArbitroController
from controllers.asistenciaentrenamiento_controller import AsistenciaEntrenamientoController
from controllers.competicion_controller import CompeticionController
from controllers.disciplinadeportiva_controller import DisciplinaDeportivaController
from controllers.entrenador_controller import EntrenadorController
from controllers.entrenadorequipo_controller import EntrenadorEquipoController
from controllers.entrenamiento_controller import EntrenamientoController
from controllers.auditoria_controller import AuditoriaController
from controllers.estadisticas_controller import EstadisticasController


def iniciar_aplicacion():

    conexion = None
    ventana = tk.Tk()

    ventana.title("Sistema de gestión SportClub")
    ventana.geometry("1100x700")
    ventana.minsize(900, 600)

    try:
        conexion = conectar()

        if conexion is None:
            messagebox.showerror(
                "Error de conexión",
                "No fue posible conectarse a la base de datos."
            )
            ventana.destroy()
            return

        def abrir_sistema(nombre_usuario, rol):

            cursor = conexion.cursor()
            try:
                cursor.execute(
                    "SET @usuario_actual = %s",
                    (nombre_usuario,)
                )
            finally:
                cursor.close()

            for elemento in ventana.winfo_children():
                elemento.destroy()

            ventana.title(
                f"Sistema SportClub - {nombre_usuario} ({rol})"
            )

            vista = MainView(ventana, rol)

            if rol.lower() == "administrador":

                ArbitroController(conexion, vista.arbitro_view)

                AsistenciaEntrenamientoController(
                    conexion, vista.asistencia_view
                )

                CompeticionController(
                    conexion, vista.competicion_view
                )

                DisciplinaDeportivaController(
                    conexion, vista.disciplina_view
                )

                EntrenadorController(
                    conexion, vista.entrenador_view
                )

                EntrenadorEquipoController(
                    conexion, vista.entrenador_equipo_view
                )

                AuditoriaController(
                    conexion, vista.auditoria_view
                )

                EstadisticasController(
                    conexion, vista.estadisticas_view
                )

            EntrenamientoController(
                conexion, vista.entrenamiento_view
            )

        LoginView(
            ventana,
            conexion,
            abrir_sistema
        )

        def cerrar_aplicacion():

            if conexion and conexion.is_connected():
                cursor = conexion.cursor()
                cursor.execute("SET @usuario_actual = NULL")
                cursor.close()
                conexion.close()

            ventana.destroy()

        ventana.protocol(
            "WM_DELETE_WINDOW",
            cerrar_aplicacion
        )

        ventana.mainloop()

    except Exception as error:

        messagebox.showerror(
            "Error al iniciar SportClub",
            str(error)
        )

        if conexion and conexion.is_connected():
            conexion.close()

        ventana.destroy()


if __name__ == "__main__":
    iniciar_aplicacion()
