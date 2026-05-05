import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd

usuarios = {
    "professor": {"senha": "1234", "tipo": "professor"},
    "aluno1": {"senha": "1234", "tipo": "aluno"},
    "aluno2": {"senha": "1234", "tipo": "aluno"},
}

# Funções auxiliares
def verificar_situacao(nota1, nota2):
    media = (nota1 + nota2) / 2
    if media >= 7.0:
        situacao = "Aprovado"
    elif media >= 5.0:
        situacao = "Em Recuperação"
    else:
        situacao = "Reprovado"
    return media, situacao

def salvar_dados():
    dados = []
    for line in treeMedias.get_children():
        valores = treeMedias.item(line)["values"]
        dados.append(valores)

    df = pd.DataFrame(data=dados, columns=colunas)
    df.to_excel("planilhaAlunos.xlsx", index=False, engine="openpyxl")
    print("Dados salvos com sucesso.")

def carregar_dados(usuario, tipo_usuario):
    try:
        df = pd.read_excel("planilhaAlunos.xlsx")
        treeMedias.delete(*treeMedias.get_children())  # limpa tabela

        if tipo_usuario == "professor":
            for _, row in df.iterrows():
                treeMedias.insert("", "end", values=(row["Aluno"], row["Nota1"], row["Nota2"], row["Média"], row["Situação"]))
        else:
            df_aluno = df[df["Aluno"] == usuario]
            for _, row in df_aluno.iterrows():
                treeMedias.insert("", "end", values=(row["Aluno"], row["Nota1"], row["Nota2"], row["Média"], row["Situação"]))
    except FileNotFoundError:
        print("Nenhum dado encontrado.")

def cadastrar_aluno(tipo_usuario):
    if tipo_usuario != "professor":
        messagebox.showwarning("Acesso Negado", "Somente professores podem adicionar alunos.")
        return

    try:
        nome = txtNome.get()
        nota1 = float(txtNota1.get())
        nota2 = float(txtNota2.get())

        media, situacao = verificar_situacao(nota1, nota2)

        treeMedias.insert("", "end", values=(nome, nota1, nota2, f"{media:.2f}", situacao))
        salvar_dados()
    except ValueError:
        print("Erro: Digite valores numéricos válidos.")
    finally:
        txtNome.delete(0, "end")
        txtNota1.delete(0, "end")
        txtNota2.delete(0, "end")

def excluir_aluno(tipo_usuario):
    if tipo_usuario != "professor":
        messagebox.showwarning("Acesso Negado", "Somente professores podem excluir registros.")
        return

    selected_item = treeMedias.selection()
    if not selected_item:
        messagebox.showerror("Erro", "Nenhum aluno selecionado para exclusão.")
        return

    treeMedias.delete(selected_item)
    salvar_dados()

# Função principal após login
def iniciar_sistema(tipo_usuario, usuario):
    janela.deiconify()  # mostra janela principal
    carregar_dados(usuario, tipo_usuario)

    btnCadastrar = tk.Button(janela, text="Cadastrar", command=lambda: cadastrar_aluno(tipo_usuario))
    if tipo_usuario == "professor":
        btnCadastrar.place(x=200, y=200)

        btnExcluir = tk.Button(janela, text="Excluir Aluno", command=lambda: excluir_aluno(tipo_usuario))
        btnExcluir.place(x=300, y=200)

# Tela de login
def abrir_tela_login():
    login_win = tk.Toplevel()
    login_win.title("Login")
    login_win.geometry("300x200")

    tk.Label(login_win, text="Usuário:").pack()
    entry_usuario = tk.Entry(login_win)
    entry_usuario.pack()

    tk.Label(login_win, text="Senha:").pack()
    entry_senha = tk.Entry(login_win, show="*")
    entry_senha.pack()

    def validar_login():
        usuario = entry_usuario.get()
        senha = entry_senha.get()

        if usuario in usuarios and usuarios[usuario]["senha"] == senha:
            tipo_usuario = usuarios[usuario]["tipo"]
            login_win.destroy()
            iniciar_sistema(tipo_usuario, usuario)
        else:
            messagebox.showerror("Erro", "Credenciais inválidas!")

    tk.Button(login_win, text="Entrar", command=validar_login).pack()

# Interface principal
janela = tk.Tk()
janela.withdraw()  # oculta até login
janela.title("Sistema de Cadastro de Alunos")
janela.geometry("820x600")

# Campos
lblNome = tk.Label(janela, text="Nome do Aluno:")
lblNota1 = tk.Label(janela, text="Nota 1")
lblNota2 = tk.Label(janela, text="Nota 2")

lblNome.place(x=100, y=50)
lblNota1.place(x=100, y=100)
lblNota2.place(x=100, y=150)

txtNome = tk.Entry(janela, bd=3)
txtNota1 = tk.Entry(janela)
txtNota2 = tk.Entry(janela)

txtNome.place(x=200, y=50)
txtNota1.place(x=200, y=100)
txtNota2.place(x=200, y=150)

# Tabela
colunas = ("Aluno", "Nota1", "Nota2", "Média", "Situação")
treeMedias = ttk.Treeview(janela, columns=colunas, show="headings")

for coluna in colunas:
    treeMedias.heading(coluna, text=coluna)
    treeMedias.column(coluna, width=100)

treeMedias.pack(padx=10, pady=10)

scrollbar = ttk.Scrollbar(janela, orient="vertical", command=treeMedias.yview)
treeMedias.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side="right", fill="y")

# Inicia login
abrir_tela_login()
janela.mainloop()
