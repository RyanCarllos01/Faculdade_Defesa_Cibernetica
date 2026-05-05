import tkinter as tk
from tkinter import ttk
from AppBD import AppBD

class PrincipalBD:
    def __init__(self, root):
        self.root = root
        self.app_bd = AppBD()
        self.root.title("Gestão de Produtos")

        # Labels e campos de entrada
        self.lbl_codigo = tk.Label(root, text="Código")
        self.lbl_codigo.grid(row=0, column=0)

        self.txt_codigo = tk.Entry(root)
        self.txt_codigo.grid(row=0, column=1)

        self.lbl_nome = tk.Label(root, text="Nome")
        self.lbl_nome.grid(row=1, column=0)

        self.txt_nome = tk.Entry(root)
        self.txt_nome.grid(row=1, column=1)

        self.lbl_preco = tk.Label(root, text="Preço")
        self.lbl_preco.grid(row=2, column=0)

        self.txt_preco = tk.Entry(root)
        self.txt_preco.grid(row=2, column=1)
        
        self.btn_cadastrar = tk.Button(root, text="Cadastrar", command=self.fcadastrarProduto)
        self.btn_cadastrar.grid(row=3, column=0)

        self.btn_atualizar = tk.Button(root, text="Atualizar", command=self.fatualizarProduto)
        self.btn_atualizar.grid(row=3, column=1)

        self.btn_excluir = tk.Button(root, text="Excluir", command=self.fexcluirProduto)
        self.btn_excluir.grid(row=3, column=2)

        self.btn_limpar = tk.Button(root, text="Limpar", command=self.flimparTela)
        self.btn_limpar.grid(row=3, column=3)

        self.tree = ttk.Treeview(root, columns=("CODIGO", "NOME", "PRECO"), show="headings")
        self.tree.heading("CODIGO", text="Código")
        self.tree.heading("NOME", text="Nome")
        self.tree.heading("PRECO", text="Preço")
        self.tree.grid(row=4, column=0, columnspan=4)

        self.carregarDadosIniciais()

def fcadastrarProduto(self):
    codigo = self.txtCodigo.get()
    nome = self.txtNome.get()
    preco = self.txtPreco.get()
    self.db.inserir_dados(nome, preco)
    self.tree.insert("", "end", values=(codigo, nome, preco))
    self.flimparTela()

def fatualizarProduto(self):
    codigo = self.txtCodigo.get()
    nome = self.txtNome.get()
    preco = self.txtPreco.get()
    self.db.atualizar_dados(codigo, nome, preco)
    self.flimparTela()
    self.carregarDadosIniciais()

def fexcluirProduto(self):
    codigo = self.txtCodigo.get()
    self.db.excluir_dados(codigo)
    self.flimparTela()
    self.carregarDadosIniciais()

def LimparTela(self):
    self.txtCodigo.delete(0, tk.END)
    self.txtNome.delete(0, tk.END)
    self.txtPreco.delete(0, tk.END)

def apresentarRegistrosSelecionados(self, event):
    item = self.tree.selection()[0]
    valores = self.tree.item(item, "values")
    self.txtCodigo.delete(0, tk.END)
    self.txtCodigo.insert(tk.END, valores[0])
    self.txtNome.delete(0, tk.END)
    self.txtNome.insert(tk.END, valores[1])
    self.txtPreco.delete(0, tk.END)
    self.txtPreco.insert(tk.END, valores[2])

def carregarDadosIniciais(self):
    for item in self.tree.get_children():
        self.tree.delete(item)
    registros = self.db.selecionar_dados()
    for registro in registros:
        self.tree.insert("", "end", values=registro)

# Criando a interface gráfica
root = tk.Tk()
app_bd = AppBD()
app_gui = PrincipalBD(root, app_bd)
root.mainloop()


