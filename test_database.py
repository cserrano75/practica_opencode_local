import os
import tempfile
import pytest

from database import Database


@pytest.fixture
def db():
    db_path = os.path.join(tempfile.gettempdir(), "test_usuarios.db")
    if os.path.exists(db_path):
        os.remove(db_path)
    db = Database(db_path)
    yield db
    db.cerrar()
    if os.path.exists(db_path):
        os.remove(db_path)


def test_crear_tabla(db):
    assert db.conn is not None


def test_registrar_usuario(db):
    ok, msg = db.registrar("testuser", "password123")
    assert ok is True
    assert msg == "Usuario registrado exitosamente"


def test_registrar_usuario_duplicado(db):
    db.registrar("testuser2", "password123")
    ok, msg = db.registrar("testuser2", "password123")
    assert ok is False
    assert "ya existe" in msg.lower()


def test_login_correcto(db):
    db.registrar("loginuser", "secret123")
    ok, tema = db.login("loginuser", "secret123")
    assert ok is True


def test_login_incorrecto(db):
    db.registrar("loginuser", "secret123")
    ok, tema = db.login("loginuser", "wrongpassword")
    assert ok is False


def test_login_usuario_inexistente(db):
    ok, tema = db.login("nonexistent", "password")
    assert ok is False


def test_actualizar_preferencia_tema(db):
    db.registrar("themetest", "password123")
    db.actualizar_preferencia_tema("themetest", 1)
    ok, tema = db.login("themetest", "password123")
    assert ok is True
    assert tema == 1


def test_login_devuelve_tema(db):
    db.registrar("themetest2", "password123", theme_preference=1)
    ok, tema = db.login("themetest2", "password123")
    assert ok is True
    assert tema == 1