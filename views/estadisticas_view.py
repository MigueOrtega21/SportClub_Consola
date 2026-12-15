
import tkinter as tk
from tkinter import ttk

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class EstadisticasView(ttk.Frame):

    def __init__(self, parent):
        super().__init__(parent)

        titulo = ttk.Label(
            self,
            text="ESTADÍSTICAS SPORTCLUB",
            font=("Arial", 16, "bold")
        )
        titulo.pack(pady=10)

        self.btn_actualizar = ttk.Button(
            self,
            text="Actualizar gráficos"
        )
        self.btn_actualizar.pack(pady=5)

        self.figura = Figure(figsize=(10, 5), dpi=100)

        self.grafico_registros = self.figura.add_subplot(121)
        self.grafico_disciplinas = self.figura.add_subplot(122)

        self.canvas = FigureCanvasTkAgg(
            self.figura,
            master=self
        )

        self.canvas.get_tk_widget().pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

    def mostrar_graficos(self, registros, disciplinas):

        self.grafico_registros.clear()
        self.grafico_disciplinas.clear()

        nombres = list(registros.keys())
        cantidades = list(registros.values())

        self.grafico_registros.bar(nombres, cantidades)
        self.grafico_registros.set_title("Registros por tabla")
        self.grafico_registros.set_ylabel("Cantidad")
        self.grafico_registros.tick_params(
            axis="x",
            rotation=65,
            labelsize=7
        )

        nombres_disciplina = [fila[0] for fila in disciplinas]
        cantidades_disciplina = [fila[1] for fila in disciplinas]

        self.grafico_disciplinas.bar(
            nombres_disciplina,
            cantidades_disciplina
        )

        self.grafico_disciplinas.set_title(
            "Entrenamientos por disciplina"
        )
        self.grafico_disciplinas.set_ylabel("Entrenamientos")
        self.grafico_disciplinas.tick_params(
            axis="x",
            rotation=45,
            labelsize=8
        )

        self.figura.tight_layout()
        self.canvas.draw()
