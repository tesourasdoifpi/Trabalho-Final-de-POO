import sqlite3

def conectar():
    conn = sqlite3.connect("biblioteca.db")
    return conn


def criar_tabela():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS editora (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cnpj TEXT NOT NULL,
            razao_social TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()