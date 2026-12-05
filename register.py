import tkinter as tk
from tkinter import messagebox
from database import Database


class RegisterWindow:
    def __init__(self, parent, db):
        self.db = db

        self.window = tk.Toplevel(parent)
        self.window.title("Registrarse")
        self.window.geometry("350x350")
        self.window.resizable(False, False)

        self.theme_var = tk.IntVar(value=0)

        frame = tk.LabelFrame(self.window, text="Registrar Nueva Cuenta", padx=20, pady=20)
        frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        tk.Label(frame, text="Usuario:").grid(row=0, column=0, sticky="w", pady=5)
        self.entry_nuser = tk.Entry(frame, width=30)
        self.entry_nuser.grid(row=0, column=1, pady=5)

        tk.Label(frame, text="Contraseña:").grid(row=1, column=0, sticky="w", pady=5)
        self.entry_npass = tk.Entry(frame, width=30, show="*")
        self.entry_npass.grid(row=1, column=1, pady=5)

        tk.Checkbutton(frame, text="Modo oscuro por defecto", variable=self.theme_var).grid(
            row=2, column=0, columnspan=2, pady=10)

        tk.Button(frame, text="Crear cuenta", bg="#4CAF50", fg="white",
                  command=self._crear_usuario).grid(row=3, column=0, columnspan=2, pady=10, sticky="ew")
        tk.Button(frame, text="Cancelar", bg="#f44336", fg="white",
                  command=self.window.destroy).grid(row=4, column=0, columnspan=2, pady=5, sticky="ew")

    def _crear_usuario(self):
        nuser = self.entry_nuser.get().strip()
        npass = self.entry_npass.get().strip()
        if not nuser or not npass:
            messagebox.showerror("Error", "Complete todos los campos")
            return
        tema_default = self.theme_var.get()
        ok, msg = self.db.registrar(nuser, npass, tema_default)
        if ok:
            messagebox.showinfo("Éxito", msg)
            self.window.destroy()
        else:
            messagebox.showerror("Error", msg)