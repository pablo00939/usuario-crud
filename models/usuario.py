import sqlite3
from config.mysqlconnection import connectToMySQL


def conectar():
    conn = sqlite3.connect(connectToMySQL.DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def crear_tabla():
    with conectar() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                correo TEXT NOT NULL
            )
        """)

def obtener_todos():
    with conectar() as conn:
        return conn.execute("SELECT * FROM usuarios").fetchall()

def obtener_por_id(usuario_id):
    with conectar() as conn:
        return conn.execute("SELECT * FROM usuarios WHERE id = ?", (usuario_id,)).fetchone()

def crear_usuario(nombre, correo):
    with conectar() as conn:
        conn.execute("INSERT INTO usuarios (nombre, correo) VALUES (?, ?)", (nombre, correo))

def actualizar_usuario(usuario_id, nombre, correo):
    with conectar() as conn:
        conn.execute("UPDATE usuarios SET nombre = ?, correo = ? WHERE id = ?", (nombre, correo, usuario_id))

def eliminar_usuario(usuario_id):
    with conectar() as conn:
        conn.execute("DELETE FROM usuarios WHERE id = ?", (usuario_id,))
