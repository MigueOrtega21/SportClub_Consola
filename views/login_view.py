
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

from models.usuario_model import UsuarioModel


class LoginView(ttk.Frame):

    def __init__(self, master, conexion, al_ingresar):
        super().__init__(master, padding=30)

        self.conexion = conexion
        self.modelo = UsuarioModel(conexion)
        self.al_ingresar = al_ingresar

        self.pack(expand=True)

        ttk.Label(
            self,
            text="SPORTCLUB",
            font=("Arial", 22, "bold")
        ).pack(pady=15)

        ttk.Label(
            self,
            text="Inicio de sesión",
            font=("Arial", 13)
        ).pack(pady=10)

        ttk.Label(self, text="Usuario").pack(anchor="w")

        self.usuario = ttk.Entry(self, width=35)
        self.usuario.pack(pady=5)

        ttk.Label(self, text="Contraseña").pack(anchor="w")

        self.contrasena = ttk.Entry(
            self,
            width=35,
            show="*"
        )
        self.contrasena.pack(pady=5)

        ttk.Button(
            self,
            text="Ingresar",
            command=self.iniciar_sesion
        ).pack(fill="x", pady=15)

        self.btn_primer_admin = ttk.Button(
            self,
            text="Crear administrador inicial",
            command=self.crear_primer_admin
        )

        self.actualizar_estado()

    def actualizar_estado(self):
        try:
            if self.modelo.contar_usuarios() == 0:
                self.btn_primer_admin.pack(fill="x", pady=5)
            else:
                self.btn_primer_admin.pack_forget()

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"No se pudo consultar la tabla de usuarios:\n{error}"
            )

    def crear_primer_admin(self):
        try:
            if self.modelo.contar_usuarios() > 0:
                messagebox.showwarning(
                    "Aviso",
                    "Ya existe un usuario registrado."
                )
                self.actualizar_estado()
                return

            nombre = simpledialog.askstring(
                "Administrador inicial",
                "Escribe el nombre de usuario:",
                parent=self
            )

            if not nombre:
                return

            contrasena = simpledialog.askstring(
                "Administrador inicial",
                "Crea una contraseña (mínimo 8 caracteres):",
                show="*",
                parent=self
            )

            if not contrasena:
                return

            confirmar = simpledialog.askstring(
                "Confirmar contraseña",
                "Escribe nuevamente la contraseña:",
                show="*",
                parent=self
            )

            if contrasena != confirmar:
                messagebox.showerror(
                    "Error",
                    "Las contraseñas no coinciden."
                )
                return

            if len(contrasena) < 8:
                messagebox.showerror(
                    "Error",
                    "La contraseña debe tener mínimo 8 caracteres."
                )
                return

            self.modelo.crear_usuario(
                nombre.strip(),
                contrasena,
                "administrador"
            )

            messagebox.showinfo(
                "SportClub",
                "Administrador creado correctamente."
            )

            self.actualizar_estado()

        except Exception as error:
            messagebox.showerror(
                "Error al crear administrador",
                str(error)
            )

    def iniciar_sesion(self):
        nombre = self.usuario.get().strip()
        contrasena = self.contrasena.get()

        if not nombre or not contrasena:
            messagebox.showwarning(
                "Datos incompletos",
                "Escribe el usuario y la contraseña."
            )
            return

        try:
            usuario = self.modelo.autenticar(
                nombre,
                contrasena
            )

            if usuario is None:
                messagebox.showerror(
                    "Acceso denegado",
                    "Usuario o contraseña incorrectos."
                )
                return

            self.al_ingresar(
                usuario["nombreUsuario"],
                usuario["rol"]
            )

        except Exception as error:
            messagebox.showerror(
                "Error de inicio de sesión",
                str(error)
            )
