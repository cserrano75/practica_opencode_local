import sqlite3
import bcrypt


class Database:
    def __init__(self, db_path="usuarios.db"):
        self.conn = sqlite3.connect(db_path)
        self.conn.execute("PRAGMA journal_mode=WAL")
        self._create_tables()

    def _create_tables(self):
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                theme_preference INTEGER DEFAULT 0
            )
        """)
        self.conn.commit()

    def registrar(self, username, password, theme_preference=0):
        password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        try:
            self.conn.execute(
                "INSERT INTO usuarios (username, password_hash, theme_preference) VALUES (?, ?, ?)",
                (username, password_hash, theme_preference)
            )
            self.conn.commit()
            return True, "Usuario registrado exitosamente"
        except sqlite3.IntegrityError:
            return False, "El nombre de usuario ya existe"

    def login(self, username, password):
        cursor = self.conn.execute("SELECT password_hash, theme_preference FROM usuarios WHERE username=?", (username,))
        row = cursor.fetchone()
        if row and bcrypt.checkpw(password.encode('utf-8'), row[0].encode('utf-8')):
            return True, row[1]
        return False, None

    def actualizar_preferencia_tema(self, username, tema):
        self.conn.execute("UPDATE usuarios SET theme_preference=? WHERE username=?", (tema, username))
        self.conn.commit()

    def cerrar(self):
        self.conn.close()