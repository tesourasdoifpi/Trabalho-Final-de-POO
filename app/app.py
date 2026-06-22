import tkinter as tk

from database.db import criar_tabela
from gui.editora_view import EditoraView
from dao.editora_dao import EditoraDAO
from models.editora import Editora


class App:

    def __init__(self, root):
        self.root = root
        self.root.title("Sistema Biblioteca")
        self.root.geometry("600x400")

        self.dao = EditoraDAO()

        # cria banco ao iniciar
        criar_tabela()

        self.menu_principal()

    # =========================
    # MENU PRINCIPAL
    # =========================
    def menu_principal(self):
        self.limpar()

        tk.Label(
            self.root,
            text="📚 SISTEMA BIBLIOTECA",
            font=("Arial", 16, "bold")
        ).pack(pady=20)

        tk.Button(
            self.root,
            text="Cadastrar Editora",
            width=30,
            command=self.tela_cadastro_editora
        ).pack(pady=10)

        tk.Button(
            self.root,
            text="Listar Editoras",
            width=30,
            command=self.tela_listar_editoras
        ).pack(pady=10)

        tk.Button(
            self.root,
            text="Sair",
            width=30,
            command=self.root.quit
        ).pack(pady=10)

    # =========================
    # CADASTRO DE EDITORA
    # =========================
    def tela_cadastro_editora(self):
        self.limpar()

        tk.Label(
            self.root,
            text="Cadastrar Editora",
            font=("Arial", 14, "bold")
        ).pack(pady=10)

        frame = tk.Frame(self.root)
        frame.pack(pady=10)

        tk.Label(frame, text="CNPJ").grid(row=0, column=0)
        self.cnpj_entry = tk.Entry(frame, width=30)
        self.cnpj_entry.grid(row=0, column=1)

        tk.Label(frame, text="Razão Social").grid(row=1, column=0)
        self.razao_entry = tk.Entry(frame, width=30)
        self.razao_entry.grid(row=1, column=1)

        tk.Button(
            self.root,
            text="Salvar",
            width=20,
            command=self.salvar_editora
        ).pack(pady=10)

        tk.Button(
            self.root,
            text="Voltar",
            width=20,
            command=self.menu_principal
        ).pack()

    # =========================
    # SALVAR EDITORA
    # =========================
    def salvar_editora(self):
        cnpj = self.cnpj_entry.get()
        razao = self.razao_entry.get()

        if not cnpj or not razao:
            tk.messagebox.showerror("Erro", "Preencha todos os campos")
            return

        editora = Editora(cnpj, razao)
        self.dao.salvar(editora)

        tk.messagebox.showinfo("Sucesso", "Editora cadastrada!")

        self.cnpj_entry.delete(0, tk.END)
        self.razao_entry.delete(0, tk.END)

    # =========================
    # LISTAGEM (TREEVIEW)
    # =========================
    def tela_listar_editoras(self):
        EditoraView(self.root, self.menu_principal)

    # =========================
    # LIMPAR TELA
    # =========================
    def limpar(self):
        for widget in self.root.winfo_children():
            widget.destroy()