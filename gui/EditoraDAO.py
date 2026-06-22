import sqlite3
from database.db import conectar 
from models.editora import Editora
import tkinter as tk
from tkinter import messagebox, ttk


class EditoraDAO:

    def salvar(self, editora: Editora):
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO editora (cnpj, razao_social)
            VALUES (?, ?)
        """, (editora.cnpj, editora.razao_social))

        conn.commit()
        conn.close()

    def listar(self):
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("SELECT cnpj, razao_social FROM editora")
        linhas = cursor.fetchall()

        conn.close()

        return [Editora(cnpj, razao) for cnpj, razao in linhas]