
from tkinter import ttk
from views.base_view import BaseView


class EntrenamientoView(BaseView):

    def __init__(self, parent):
        super().__init__(parent)

        self.campos = {}

        formulario = ttk.LabelFrame(
            self,
            text="Información del entrenamiento",
            padding=8
        )
        formulario.pack(fill="x", padx=10, pady=3)

        etiquetas = [
            ("ID Disciplina", "idDisciplina"),
            ("ID Entrenador", "idEntrenador"),
            ("Fecha", "fecha"),
            ("Hora", "hora"),
            ("Lugar", "lugar")
        ]

        for fila, (texto, clave) in enumerate(etiquetas):
            ttk.Label(
                formulario,
                text=texto
            ).grid(row=fila, column=0, padx=5, pady=3, sticky="w")

            entrada = ttk.Entry(formulario, width=35)
            entrada.grid(row=fila, column=1, padx=5, pady=3)
            self.campos[clave] = entrada

        participantes = ttk.LabelFrame(
            self,
            text="Participantes del entrenamiento",
            padding=8
        )
        participantes.pack(fill="x", padx=10, pady=3)

        ttk.Label(participantes, text="Documento").grid(
            row=0, column=0, padx=5, pady=4
        )

        self.campo_documento = ttk.Entry(participantes, width=20)
        self.campo_documento.grid(row=0, column=1, padx=5, pady=4)

        ttk.Label(participantes, text="Nombre").grid(
            row=0, column=2, padx=5, pady=4
        )

        self.campo_nombre = ttk.Entry(participantes, width=25)
        self.campo_nombre.grid(row=0, column=3, padx=5, pady=4)

        ttk.Label(participantes, text="Estado").grid(
            row=0, column=4, padx=5, pady=4
        )

        self.campo_estado = ttk.Combobox(
            participantes,
            values=("Asistió", "No asistió", "Justificado"),
            state="readonly",
            width=15
        )
        self.campo_estado.grid(row=0, column=5, padx=5, pady=4)

        self.btn_agregar_participante = ttk.Button(
            participantes,
            text="Agregar participante"
        )
        self.btn_agregar_participante.grid(
            row=1, column=1, columnspan=2, pady=5
        )

        self.btn_quitar_participante = ttk.Button(
            participantes,
            text="Quitar seleccionado"
        )
        self.btn_quitar_participante.grid(
            row=1, column=3, columnspan=2, pady=5
        )

        self.tabla_participantes = ttk.Treeview(
            participantes,
            columns=("documento", "nombre", "estado"),
            show="headings",
            height=2
        )

        for columna, titulo in [
            ("documento", "Documento"),
            ("nombre", "Nombre"),
            ("estado", "Estado")
        ]:
            self.tabla_participantes.heading(columna, text=titulo)

        self.tabla_participantes.column("documento", width=130)
        self.tabla_participantes.column("nombre", width=220)
        self.tabla_participantes.column("estado", width=130)

        self.tabla_participantes.grid(
            row=2,
            column=0,
            columnspan=6,
            sticky="ew",
            padx=5,
            pady=4
        )

        botones = ttk.Frame(self)
        botones.pack(pady=3)

        self.btn_registrar = ttk.Button(
            botones, text="Registrar"
        )
        self.btn_registrar.pack(side="left", padx=5)

        self.btn_registrar_maestro_detalle = ttk.Button(
            botones,
            text="Registrar entrenamiento + participantes"
        )
        self.btn_registrar_maestro_detalle.pack(side="left", padx=5)

        self.btn_actualizar = ttk.Button(
            botones, text="Actualizar"
        )
        self.btn_actualizar.pack(side="left", padx=5)

        self.btn_eliminar = ttk.Button(
            botones, text="Eliminar"
        )
        self.btn_eliminar.pack(side="left", padx=5)

        self.btn_limpiar = ttk.Button(
            botones, text="Limpiar"
        )
        self.btn_limpiar.pack(side="left", padx=5)

        self.tabla = self.crear_tabla(
            (
                "idEntrenamiento",
                "idDisciplina",
                "idEntrenador",
                "fecha",
                "hora",
                "lugar"
            ),
            (
                "ID",
                "ID Disciplina",
                "ID Entrenador",
                "Fecha",
                "Hora",
                "Lugar"
            )
        )

        self.tabla.configure(height=3)

        self.tabla.pack(
            fill="x",
            expand=False,
            padx=10,
            pady=3
        )

        # CONSULTAS Y REPORTES

        consulta = ttk.LabelFrame(
            self,
            text="Consulta por fechas y generación de reportes",
            padding=8
        )
        consulta.pack(
            fill="x",
            expand=False,
            padx=10,
            pady=3
        )

        # FECHAS Y BOTONES EN UNA SOLA FILA

        ttk.Label(
            consulta,
            text="Fecha inicial"
        ).grid(row=0, column=0, padx=4, pady=5)

        self.fecha_inicio = ttk.Entry(consulta, width=13)
        self.fecha_inicio.grid(row=0, column=1, padx=4, pady=5)

        ttk.Label(
            consulta,
            text="Fecha final"
        ).grid(row=0, column=2, padx=4, pady=5)

        self.fecha_fin = ttk.Entry(consulta, width=13)
        self.fecha_fin.grid(row=0, column=3, padx=4, pady=5)

        self.btn_consultar_fechas = ttk.Button(
            consulta,
            text="Consultar por fechas"
        )
        self.btn_consultar_fechas.grid(
            row=0, column=4, padx=4, pady=5
        )

        self.btn_exportar_excel = ttk.Button(
            consulta,
            text="Exportar Excel"
        )
        self.btn_exportar_excel.grid(
            row=0, column=5, padx=4, pady=5
        )

        self.btn_generar_pdf = ttk.Button(
            consulta,
            text="Generar PDF seleccionado"
        )
        self.btn_generar_pdf.grid(
            row=0, column=6, padx=4, pady=5
        )

        # TABLA DE RESULTADOS

        self.tabla_consultas = ttk.Treeview(
            consulta,
            columns=(
                "id",
                "fecha",
                "hora",
                "lugar",
                "disciplina",
                "entrenador",
                "documento",
                "participante",
                "estado"
            ),
            show="headings",
            height=3
        )

        columnas = [
            ("id", "ID"),
            ("fecha", "Fecha"),
            ("hora", "Hora"),
            ("lugar", "Lugar"),
            ("disciplina", "ID Disciplina"),
            ("entrenador", "ID Entrenador"),
            ("documento", "Documento"),
            ("participante", "Participante"),
            ("estado", "Estado")
        ]

        for columna, titulo in columnas:
            self.tabla_consultas.heading(
                columna,
                text=titulo
            )
            self.tabla_consultas.column(
                columna,
                width=115
            )

        self.tabla_consultas.grid(
            row=1,
            column=0,
            columnspan=7,
            sticky="ew",
            padx=5,
            pady=5
        )

        consulta.columnconfigure(0, weight=1)
        consulta.rowconfigure(1, weight=1)
