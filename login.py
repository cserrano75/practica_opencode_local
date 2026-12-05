import tkinter as tk
from tkinter import messagebox
from database import Database


class LoginWindow:
    def __init__(self, root, db):
        self.root = root
        self.db = db
        self.theme_var = tk.IntVar(value=0)

        self.root.title("Sistema de Ingreso Seguro")
        self.root.geometry("350x400")
        self.root.resizable(False, False)

        self._crear_widgets()
        self._aplicar_tema()

    def _crear_widgets(self):
        self.frame = tk.LabelFrame(self.root, text="Ingreso de Usuario", padx=20, pady=20)
        self.frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        tk.Label(self.frame, text="Usuario:").grid(row=0, column=0, sticky="w", pady=5)
        self.entry_usuario = tk.Entry(self.frame, width=30)
        self.entry_usuario.grid(row=0, column=1, pady=5)

        tk.Label(self.frame, text="Contraseña:").grid(row=1, column=0, sticky="w", pady=5)
        self.entry_pass = tk.Entry(self.frame, width=30, show="*")
        self.entry_pass.grid(row=1, column=1, pady=5)

        tk.Checkbutton(self.frame, text="Modo oscuro", variable=self.theme_var,
                       command=self._cambiar_tema).grid(row=2, column=0, columnspan=2, pady=10)

        tk.Button(self.frame, text="Iniciar Sesión", bg="#4CAF50", fg="white",
                  command=self._intentar_login).grid(row=3, column=0, columnspan=2, pady=10, sticky="ew")

        tk.Button(self.frame, text="Registrarse", bg="#2196F3", fg="white",
                  command=self._abrir_registro).grid(row=4, column=0, columnspan=2, pady=5, sticky="ew")

        self.status = tk.Label(self.frame, text="", fg="green")
        self.status.grid(row=5, column=0, columnspan=2, pady=5)

    def _aplicar_tema(self):
        if self.theme_var.get():
            self.root.configure(bg="#2b2b2b")
        else:
            self.root.configure(bg="#f0f0f0")
        self._estilo_widgets(self.frame, self.theme_var.get())

    def _estilo_widgets(self, widget, oscuro):
        try:
            if oscuro:
                widget.configure(bg="#2b2b2b", fg="white")
                if isinstance(widget, tk.Entry):
                    widget.configure(bg="#3c3c3c", fg="white", insertbackground="white")
                if isinstance(widget, tk.Button):
                    widget.configure(bg="#4CAF50", fg="white")
                if isinstance(widget, tk.Checkbutton):
                    widget.configure(bg="#2b2b2b", fg="white")
            else:
                widget.configure(bg="#f0f0f0", fg="black")
                if isinstance(widget, tk.Entry):
                    widget.configure(bg="white", fg="black", insertbackground="black")
                if isinstance(widget, tk.Button):
                    widget.configure(bg="#4CAF50", fg="black")
                if isinstance(widget, tk.Checkbutton):
                    widget.configure(bg="#f0f0f0", fg="black")
        except:
            pass
        for child in widget.winfo_children():
            self._estilo_widgets(child, oscuro)

    def _cambiar_tema(self):
        self._aplicar_tema()

    def _intentar_login(self):
        username = self.entry_usuario.get().strip()
        password = self.entry_pass.get().strip()
        if not username or not password:
            messagebox.showerror("Error", "Complete todos los campos")
            return

        ok, tema_guardado = self.db.login(username, password)
        if ok:
            tema = self.theme_var.get() if tema_guardado is None else tema_guardado
            self.root.usuario_logado = username
            self.root.tema_preferido = tema
            self.root.destroy()
        else:
            messagebox.showerror("Error", "Usuario o contraseña incorrectos")

    def _abrir_registro(self):
        from register import RegisterWindow
        RegisterWindow(self.root, self.db)


class LoginApp:
    def __init__(self, root, db):
        self.root = root
        self.db = db
        self.login_window = LoginWindow(root, db)

    def run(self):
        self.root.mainloop()

    def get_user_data(self):
        if hasattr(self.root, 'usuario_logado'):
            return self.root.usuario_logado, self.root.tema_preferido
        return None, None