
from tkinter import ttk
from views.base_view import BaseView


class CompeticionView(BaseView):

    def __init__(self, parent):
        super().__init__(parent)

        self.campos = {}

        self.crear_formulario()
        self.crear_botones()
        self.crear_tabla_competiciones()

    def crear_formulario(self):

        formulario = ttk.LabelFrame(
            self,
            text="Información de la competición",
            padding=15
        )

        formulario.pack(fill="x", padx=10, pady=10)

        campos = [
            ("Nombre", "nombre"),
            ("Fecha (AAAA-MM-DD)", "fecha"),
            ("Lugar", "lugar"),
            ("ID Disciplina", "idDisciplina")
        ]

        for fila, (etiqueta, campo) in enumerate(campos):

            ttk.Label(
                formulario,
                text=etiqueta
            ).grid(
                row=fila,
                column=0,
                padx=10,
                pady=7,
                sticky="w"
            )

            entrada = ttk.Entry(
                formulario,
                width=35
            )

            entrada.grid(
                row=fila,
                column=1,
                padx=10,
                pady=7
            )

            self.campos[campo] = entrada

    def crear_botones(self):

        contenedor = ttk.Frame(self)
        contenedor.pack(pady=10)

        self.btn_registrar = ttk.Button(
            contenedor,
            text="Registrar"
        )
        self.btn_registrar.pack(side="left", padx=5)

        self.btn_actualizar = ttk.Button(
            contenedor,
            text="Actualizar"
        )
        self.btn_actualizar.pack(side="left", padx=5)

        self.btn_eliminar = ttk.Button(
            contenedor,
            text="Eliminar"
        )
        self.btn_eliminar.pack(side="left", padx=5)

        self.btn_limpiar = ttk.Button(
            contenedor,
            text="Limpiar"
        )
        self.btn_limpiar.pack(side="left", padx=5)

    def crear_tabla_competiciones(self):

        columnas = (
            "idCompeticion",
            "nombre",
            "fecha",
            "lugar",
            "idDisciplina"
        )

        self.tabla = ttk.Treeview(
            self,
            columns=columnas,
            show="headings",
            height=12
        )

        for columna in columnas:
            self.tabla.heading(
                columna,
                text=columna
            )

            self.tabla.column(
                columna,
                width=150,
                anchor="center"
            )

        self.tabla.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )
