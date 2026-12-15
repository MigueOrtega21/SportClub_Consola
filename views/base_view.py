
import tkinter as tk
from tkinter import ttk, messagebox


class BaseView(ttk.Frame):

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

    def crear_tabla(self, columnas, encabezados):
        tabla = ttk.Treeview(
            self,
            columns=columnas,
            show="headings",
            height=12
        )

        for columna, encabezado in zip(columnas, encabezados):
            tabla.heading(columna, text=encabezado)
            tabla.column(columna, anchor="center", width=130)

        tabla.pack(fill="both", expand=True, padx=10, pady=10)

        return tabla

    def mostrar_mensaje(self, titulo, mensaje):
        messagebox.showinfo(titulo, mensaje)

    def mostrar_error(self, titulo, mensaje):
        messagebox.showerror(titulo, mensaje)

    def confirmar_eliminacion(self):
        return messagebox.askyesno(
            "Confirmar eliminación",
            "¿Está seguro de eliminar este registro?"
        )

    def limpiar_tabla(self, tabla):
        for elemento in tabla.get_children():
            tabla.delete(elemento)

    def limpiar_campos(self, campos):
        for campo in campos:
            if isinstance(campo, ttk.Combobox):
                campo.set("")
            elif isinstance(campo, (tk.Entry, ttk.Entry)):
                campo.delete(0, tk.END)
