
from tkinter import ttk

from views.arbitro_view import ArbitroView
from views.asistenciaentrenamiento_view import AsistenciaEntrenamientoView
from views.competicion_view import CompeticionView
from views.disciplinadeportiva_view import DisciplinaDeportivaView
from views.entrenador_view import EntrenadorView
from views.entrenadorequipo_view import EntrenadorEquipoView
from views.entrenamiento_view import EntrenamientoView
from views.auditoria_view import AuditoriaView
from views.estadisticas_view import EstadisticasView


class MainView(ttk.Frame):

    def __init__(self, master, rol="administrador"):
        super().__init__(master)

        self.rol = rol.lower()
        self.pack(fill="both", expand=True)

        encabezado = ttk.Frame(self)
        encabezado.pack(fill="x", padx=10, pady=5)

        ttk.Label(
            encabezado,
            text=f"Usuario conectado: {self.rol.upper()}",
            font=("Arial", 10, "bold")
        ).pack(side="right")

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        self.arbitro_view = ArbitroView(self.notebook)
        self.asistencia_view = AsistenciaEntrenamientoView(self.notebook)
        self.competicion_view = CompeticionView(self.notebook)
        self.disciplina_view = DisciplinaDeportivaView(self.notebook)
        self.entrenador_view = EntrenadorView(self.notebook)
        self.entrenador_equipo_view = EntrenadorEquipoView(self.notebook)
        self.entrenamiento_view = EntrenamientoView(self.notebook)

        self.auditoria_view = None
        self.estadisticas_view = None

        if self.rol == "administrador":

            self.notebook.add(self.arbitro_view, text="Árbitros")
            self.notebook.add(self.asistencia_view, text="Asistencias")
            self.notebook.add(self.competicion_view, text="Competiciones")
            self.notebook.add(self.disciplina_view, text="Disciplinas")
            self.notebook.add(self.entrenador_view, text="Entrenadores")
            self.notebook.add(self.entrenador_equipo_view, text="Entrenador equipo")
            self.notebook.add(self.entrenamiento_view, text="Entrenamientos")

            self.auditoria_view = AuditoriaView(self.notebook)
            self.notebook.add(self.auditoria_view, text="Auditoría")

            self.estadisticas_view = EstadisticasView(self.notebook)
            self.notebook.add(self.estadisticas_view, text="Estadísticas")

        elif self.rol == "operador":

            self.notebook.add(
                self.entrenamiento_view,
                text="Entrenamientos"
            )

            self.configurar_operador()

        else:
            raise ValueError("Rol de usuario no válido.")

    def configurar_operador(self):

        vista = self.entrenamiento_view

        vista.btn_actualizar.pack_forget()
        vista.btn_eliminar.pack_forget()
