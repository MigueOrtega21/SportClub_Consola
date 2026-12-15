
from tkinter import ttk
from views.base_view import BaseView


class EntrenadorEquipoView(BaseView):

    def __init__(self, parent):
        super().__init__(parent)

        self.campos = {}

        formulario = ttk.LabelFrame(
            self,
            text="Información del entrenador de equipo",
            padding=10
        )
        formulario.pack(fill="x", padx=10, pady=10)

        etiquetas = [
            ("ID Entrenador", "idEntrenador"),
            ("Nombre del equipo", "nombreEquipo"),
            ("Categoría", "categoria")
        ]

        for fila, (texto, clave) in enumerate(etiquetas):
            ttk.Label(
                formulario,
                text=texto
            ).grid(
                row=fila,
                column=0,
                padx=5,
                pady=5,
                sticky="w"
            )

            entrada = ttk.Entry(formulario, width=35)
            entrada.grid(
                row=fila,
                column=1,
                padx=5,
                pady=5
            )

            self.campos[clave] = entrada

        botones = ttk.Frame(self)
        botones.pack(pady=10)

        self.btn_registrar = ttk.Button(
            botones,
            text="Registrar"
        )
        self.btn_registrar.pack(side="left", padx=5)

        self.btn_actualizar = ttk.Button(
            botones,
            text="Actualizar"
        )
        self.btn_actualizar.pack(side="left", padx=5)

        self.btn_eliminar = ttk.Button(
            botones,
            text="Eliminar"
        )
        self.btn_eliminar.pack(side="left", padx=5)

        self.btn_limpiar = ttk.Button(
            botones,
            text="Limpiar"
        )
        self.btn_limpiar.pack(side="left", padx=5)

        self.tabla = self.crear_tabla(
            (
                "idEntrenadorEquipo",
                "idEntrenador",
                "nombreEquipo",
                "categoria"
            ),
            (
                "ID",
                "ID Entrenador",
                "Nombre del equipo",
                "Categoría"
            )
        )

        self.tabla.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )
