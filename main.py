import tkinter as tk
from tkinter import messagebox
from database import Database
from login import LoginApp


class MainWindow:
    def __init__(self, root, db, usuario, tema_inicial):
        self.root = root
        self.db = db
        self.usuario = usuario
        self.tema = tema_inicial

        self.window = tk.Toplevel(root)
        self.window.title("Panel Principal")
        self.window.geometry("800x600")
        self.window.protocol("WM_DELETE_WINDOW", self._on_cerrar)

        self._crear_widgets()
        self._aplicar_tema()

    def _crear_widgets(self):
        top_frame = tk.Frame(self.window, bg=self._bg_color(), height=40)
        top_frame.pack(fill=tk.X, padx=10, pady=5)
        top_frame.pack_propagate(False)

        tk.Label(top_frame, text=f"Usuario: {self.usuario}", bg=self._bg_color(),
                 fg="white" if self.tema else "black", font=("Arial", 10, "bold")).pack(side="left", padx=10)

        tk.Button(top_frame, text="🌓" if self.tema else "☀️", command=self._toggle_tema,
                  bg=self._bg_color()).pack(side="right", padx=10)

        center = tk.Frame(self.window, bg=self._bg_color_principal())
        center.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        tk.Label(center, text="Panel Principal - Bienvenido",
                 bg=self._bg_color_principal(), fg="black" if self.tema else "white",
                 font=("Arial", 16)).pack(expand=True)

        left = tk.Frame(center, width=150, bg=self._bg_color_lateral())
        left.pack(side="left", fill="y", padx=(0, 5))
        left.pack_propagate(False)

        tk.Label(left, text="Menú", bg=self._bg_color_lateral(),
                 fg="white" if self.tema else "black", font=("Arial", 10, "bold")).pack(pady=10)
        tk.Button(left, text="Opción 1", bg="#2196F3", fg="white",
                  command=self._accion).pack(fill=tk.X, padx=5, pady=5)
        tk.Button(left, text="Cerrar sesión", bg="#f44336", fg="white",
                  command=self._cerrar_sesion).pack(fill=tk.X, padx=5, pady=5)

        right = tk.Frame(center, bg=self._bg_color_principal())
        right.pack(side="right", fill=tk.BOTH, expand=True, padx=(5, 0))

    def _bg_color(self):
        return "#2b2b2b" if self.tema else "#f0f0f0"

    def _bg_color_principal(self):
        return "#1e1e1e" if self.tema else "#ffffff"

    def _bg_color_lateral(self):
        return "#1e1e1e" if self.tema else "#e0e0f0"

    def _aplicar_tema(self):
        self.window.configure(bg=self._bg_color())
        for widget in self.window.winfo_children():
            self._estilo_recursivo(widget, self.tema)

    def _estilo_recursivo(self, widget, oscuro):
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
            self._estilo_recursivo(child, oscuro)

    def _toggle_tema(self):
        self.tema = not self.tema
        self._aplicar_tema()
        try:
            self.db.actualizar_preferencia_tema(self.usuario, 1 if self.tema else 0)
        except Exception:
            pass

    def _accion(self):
        messagebox.showinfo("Acción", "Opción seleccionada")

    def _cerrar_sesion(self):
        self.window.destroy()
        self.root.quit()

    def _on_cerrar(self):
        self._cerrar_sesion()

    def run(self):
        self.window.mainloop()


def main():
    root = tk.Tk()
    db = Database()
    try:
        root.protocol("WM_DELETE_WINDOW", root.quit)
        login_app = LoginApp(root, db)
        login_app.run()

        usuario, tema = login_app.get_user_data()
        if usuario is not None:
            root.withdraw()
            MainWindow(root, db, usuario, tema).run()
    finally:
        db.cerrar()
        root.destroy()


if __name__ == "__main__":
    main()