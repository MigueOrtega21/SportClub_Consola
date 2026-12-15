
from tkinter import ttk
from views.base_view import BaseView


class AuditoriaView(BaseView):

    def __init__(self, parent):
        super().__init__(parent)

        titulo = ttk.Label(
            self,
            text="BITÁCORA DE AUDITORÍA",
            font=("Arial", 14, "bold")
        )
        titulo.pack(pady=10)

        descripcion = ttk.Label(
            self,
            text="Registro de operaciones realizadas en el sistema SportClub"
        )
        descripcion.pack(pady=5)

        botones = ttk.Frame(self)
        botones.pack(fill="x", padx=10, pady=5)

        self.btn_actualizar = ttk.Button(
            botones,
            text="Actualizar registros"
        )
        self.btn_actualizar.pack(side="left", padx=5)

        columnas = (
            "id",
            "usuario",
            "accion",
            "tabla",
            "fecha",
            "descripcion"
        )

        self.tabla = ttk.Treeview(
            self,
            columns=columnas,
            show="headings",
            height=20
        )

        encabezados = [
            ("id", "ID"),
            ("usuario", "Usuario"),
            ("accion", "Acción"),
            ("tabla", "Tabla afectada"),
            ("fecha", "Fecha y hora"),
            ("descripcion", "Descripción")
        ]

        for columna, texto in encabezados:
            self.tabla.heading(columna, text=texto)

        self.tabla.column("id", width=50)
        self.tabla.column("usuario", width=130)
        self.tabla.column("accion", width=100)
        self.tabla.column("tabla", width=160)
        self.tabla.column("fecha", width=160)
        self.tabla.column("descripcion", width=450)

        self.tabla.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )
