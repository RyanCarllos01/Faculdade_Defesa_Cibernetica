import tkinter as tk
from tkinter import messagebox

def submit():
    # Recuperando os dados dos campos de entrada
    nome = nome_entry.get()
    email = email_entry.get()
    
    # Verifica qual radiobutton está selecionado
    linguagem_preferida = linguagem_var.get()
    
    # Imprime os dados no controle
    print("Nome:", nome)
    print("Email:", email)
    print("Linguagem Preferida:", linguagem_preferida)
    
    # Mostra uma caixa de mensagem com os dados
    messagebox.showinfo(
        "Dados Submetidos",
        f"Nome: {nome}\nEmail: {email}\nLinguegem Preferida: {linguagem_preferida}")
    
    # Cria a janela principal
    root = tk.TK()
    root.title("Formulário de Inscrição")
    
    # Cria um frame para conter os widgets
    frame = tk.Frame(root)
    frame.pack(padx=10, pady=10)
    
    # Label para o campo "Nome"
    nome_label = tk.Label(frame, text="Nome:")
    nome_entry.grid(row=0, column=1)
    
    # Campo de entrada apra "Nome"
    nome_entry = tk.Entry(frame)
    nome_entry.grid(row=0, column=1)
    
    # Label para o campo "Email"
    email_label = tk.Label(frame, text="Email:")
    email_label.grid(row=1, column=0, sticky="e")
    
    # Campok de entrada para "Email"
    email_entry = tk.Entry(frame)
    email_entry.grid(row=1, column=1)
    
    # Variável para armazenar a escolha da linguagem
    linguagem_var = tk.StringVar(value="Python")
    
    # Radiobutton para "Python"
    python_radio = tk.Radiobutton(frame, text="Python", variable=linguagem_var, value="Python")
    python_radio.grid(row=2, column=0)
    
# Radiobutton "Java"
java_radio = tk.Radiobutton(frame, text="Java", variable=linguagem_var, value= "Java")
java_radio.grid(row=2, column=1)

# Botão de submissão
submit_button = tk.Button(frame, text="Submeter", command=submit)

#Inicializa o loop da GUI
root.mainloop()