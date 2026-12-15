
import os
from tkinter import filedialog, messagebox

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter


def exportar_pdf_entrenamiento(conexion, id_entrenamiento):

    cursor = conexion.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                e.idEntrenamiento,
                e.fecha,
                e.hora,
                e.lugar,
                d.nombre AS disciplina,
                CONCAT(en.nombre, ' ', en.apellido) AS entrenador
            FROM entrenamiento e
            INNER JOIN disciplinadeportiva d
                ON e.idDisciplina = d.idDisciplina
            INNER JOIN entrenador en
                ON e.idEntrenador = en.idEntrenador
            WHERE e.idEntrenamiento = %s
        """, (id_entrenamiento,))

        entrenamiento = cursor.fetchone()

        if not entrenamiento:
            raise ValueError("No se encontró el entrenamiento.")

        cursor.execute("""
            SELECT
                documentoParticipante,
                nombreParticipante,
                estado
            FROM asistenciaentrenamiento
            WHERE idEntrenamiento = %s
            ORDER BY nombreParticipante
        """, (id_entrenamiento,))

        participantes = cursor.fetchall()

    finally:
        cursor.close()

    ruta = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("Archivo PDF", "*.pdf")],
        initialfile=f"entrenamiento_{id_entrenamiento}.pdf"
    )

    if not ruta:
        return

    documento = SimpleDocTemplate(
        ruta,
        pagesize=letter
    )

    estilos = getSampleStyleSheet()
    contenido = []

    contenido.append(
        Paragraph("SPORTCLUB", estilos["Title"])
    )

    contenido.append(
        Paragraph(
            "Constancia de entrenamiento",
            estilos["Heading2"]
        )
    )

    contenido.append(Spacer(1, 15))

    datos = [
        ["Identificación", str(entrenamiento["idEntrenamiento"])],
        ["Disciplina", entrenamiento["disciplina"]],
        ["Entrenador", entrenamiento["entrenador"]],
        ["Fecha", str(entrenamiento["fecha"])],
        ["Hora", str(entrenamiento["hora"])],
        ["Lugar", entrenamiento["lugar"] or "No especificado"]
    ]

    tabla_datos = Table(datos, colWidths=[130, 350])

    tabla_datos.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), colors.lightgrey),
        ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8)
    ]))

    contenido.append(tabla_datos)
    contenido.append(Spacer(1, 20))

    contenido.append(
        Paragraph("Participantes", estilos["Heading2"])
    )

    filas = [
        ["Documento", "Nombre", "Estado"]
    ]

    for participante in participantes:
        filas.append([
            participante["documentoParticipante"],
            participante["nombreParticipante"],
            participante["estado"]
        ])

    if not participantes:
        filas.append(["-", "Sin participantes registrados", "-"])

    tabla_participantes = Table(
        filas,
        colWidths=[130, 220, 130],
        repeatRows=1
    )

    tabla_participantes.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#263B5A")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
    ]))

    contenido.append(tabla_participantes)

    documento.build(contenido)

    messagebox.showinfo(
        "SportClub",
        f"PDF generado correctamente:\n{ruta}"
    )


def exportar_excel_entrenamientos(
    conexion,
    fecha_inicio,
    fecha_fin
):

    cursor = conexion.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                e.idEntrenamiento,
                e.fecha,
                e.hora,
                e.lugar,
                d.nombre AS disciplina,
                CONCAT(en.nombre, ' ', en.apellido) AS entrenador,
                COUNT(a.idAsistencia) AS total_participantes
            FROM entrenamiento e
            INNER JOIN disciplinadeportiva d
                ON e.idDisciplina = d.idDisciplina
            INNER JOIN entrenador en
                ON e.idEntrenador = en.idEntrenador
            LEFT JOIN asistenciaentrenamiento a
                ON e.idEntrenamiento = a.idEntrenamiento
            WHERE e.fecha BETWEEN %s AND %s
            GROUP BY
                e.idEntrenamiento,
                e.fecha,
                e.hora,
                e.lugar,
                d.nombre,
                en.nombre,
                en.apellido
            ORDER BY e.fecha, e.hora
        """, (fecha_inicio, fecha_fin))

        registros = cursor.fetchall()

    finally:
        cursor.close()

    ruta = filedialog.asksaveasfilename(
        defaultextension=".xlsx",
        filetypes=[("Archivo Excel", "*.xlsx")],
        initialfile="reporte_entrenamientos.xlsx"
    )

    if not ruta:
        return

    libro = Workbook()
    hoja = libro.active
    hoja.title = "Entrenamientos"

    hoja.append([
        "ID",
        "Fecha",
        "Hora",
        "Lugar",
        "Disciplina",
        "Entrenador",
        "Total participantes"
    ])

    for registro in registros:
        hoja.append([
            registro["idEntrenamiento"],
            str(registro["fecha"]),
            str(registro["hora"]),
            registro["lugar"] or "",
            registro["disciplina"],
            registro["entrenador"],
            registro["total_participantes"]
        ])

    ultima_fila = hoja.max_row

    hoja.append([
        "TOTAL",
        "",
        "",
        "",
        "",
        "Entrenamientos:",
        len(registros)
    ])

    for celda in hoja[1]:
        celda.font = Font(bold=True, color="FFFFFF")
        celda.fill = PatternFill(
            fill_type="solid",
            fgColor="263B5A"
        )
        celda.alignment = Alignment(horizontal="center")

    for celda in hoja[ultima_fila + 1]:
        celda.font = Font(bold=True)

    for columna in hoja.columns:
        letra = get_column_letter(columna[0].column)
        ancho = max(
            len(str(celda.value or ""))
            for celda in columna
        )
        hoja.column_dimensions[letra].width = ancho + 4

    hoja.freeze_panes = "A2"
    hoja.auto_filter.ref = f"A1:G{ultima_fila}"

    libro.save(ruta)

    messagebox.showinfo(
        "SportClub",
        f"Excel generado correctamente:\n{ruta}"
    )
