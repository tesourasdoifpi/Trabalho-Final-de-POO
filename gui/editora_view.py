import tkinter as tk
from tkinter import messagebox, ttk

from models.editora import Editora
from dao.editora_dao import EditoraDAO


class EditoraView:

    def __init__(self, root, voltar_menu_callback):
        self.root = root
        self.dao = EditoraDAO()
        self.voltar_menu = voltar_menu_callback

        self.tela()

    # =========================
    # TELA PRINCIPAL
    # =========================
    def tela(self):
        self.limpar()

        tk.Label(
            self.root,
            text="Editoras Cadastradas",
            font=("Arial", 14, "bold")
        ).pack(pady=10)

        # =========================
        # TREEVIEW
        # =========================
        frame = tk.Frame(self.root)
        frame.pack()

        self.tree = ttk.Treeview(frame, columns=("cnpj", "razao"), show="headings")

        self.tree.heading("cnpj", text="CNPJ")
        self.tree.heading("razao", text="Razão Social")

        self.tree.column("cnpj", width=150)
        self.tree.column("razao", width=250)

        self.tree.pack()

        # =========================
        # BOTÕES
        # =========================
        tk.Button(
            self.root,
            text="Atualizar",
            command=self.carregar
        ).pack(pady=5)

        tk.Button(
            self.root,
            text="Editar Selecionado",
            command=self.editar
        ).pack(pady=5)

        tk.Button(
            self.root,
            text="Excluir Selecionado",
            command=self.excluir
        ).pack(pady=5)

        tk.Button(
            self.root,
            text="Voltar ao Menu",
            command=self.voltar_menu
        ).pack(pady=5)

        self.carregar()

    # =========================
    # CARREGAR DADOS
    # =========================
    def carregar(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        editoras = self.dao.listar()

        for e in editoras:
            self.tree.insert("", "end", values=(e.cnpj, e.razao_social))

    # =========================
    # EDITAR
    # =========================
    def editar(self):
        item = self.tree.focus()

        if not item:
            messagebox.showwarning("Aviso", "Selecione uma editora")
            return

        cnpj, razao = self.tree.item(item, "values")

        janela = tk.Toplevel(self.root)
        janela.title("Editar Editora")

        tk.Label(janela, text="CNPJ").grid(row=0, column=0)
        entry_cnpj = tk.Entry(janela)
        entry_cnpj.insert(0, cnpj)
        entry_cnpj.config(state="disabled")
        entry_cnpj.grid(row=0, column=1)

        tk.Label(janela, text="Razão Social").grid(row=1, column=0)
        entry_razao = tk.Entry(janela)
        entry_razao.insert(0, razao)
        entry_razao.grid(row=1, column=1)

        def salvar():
            nova_razao = entry_razao.get()

            if not nova_razao:
                messagebox.showerror("Erro", "Preencha a razão social")
                return

            self.dao.atualizar(cnpj, nova_razao)
            messagebox.showinfo("Sucesso", "Editora atualizada")

            janela.destroy()
            self.carregar()

        tk.Button(janela, text="Salvar", command=salvar).grid(row=2, column=0, columnspan=2)

    # =========================
    # EXCLUIR
    # =========================
    def excluir(self):
        item = self.tree.focus()

        if not item:
            messagebox.showwarning("Aviso", "Selecione uma editora")
            return

        cnpj, _ = self.tree.item(item, "values")

        confirmar = messagebox.askyesno("Confirmação", "Deseja excluir?")

        if confirmar:
            self.dao.excluir(cnpj)
            self.carregar()

    # =========================
    # LIMPAR TELA
    # =========================
    def limpar(self):
        for widget in self.root.winfo_children():
            widget.destroy()