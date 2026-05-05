import os

# Abrindo o arquivo no modo escrita
arquivo1 = open ("exemplo.txt",'w', encoding='utf-8')

# Exibindo os atributos do arquivo
print("Nome do arquivo:", arquivo1.name)
print("Modo de abertura:", arquivo1.mode)
print ("Arquivo está fechado?", arquivo1.closed)

# Escrevendo no arquivo
arquivo1.write("Olá, Mundo")
# exit() # encerra o programa
# Fechando o arquivo
arquivo1.close()

# Verificando se o arquivo está fechado
print("Arquivo está fechado agora?", arquivo1.closed)

# Exibindo caminhos relativo e absoluto 
relpath = os.path.relpath('exemplo.txt')
abspath = os.path.abspath('exemplo.txt')

print ("Caminho relativo:", relpath)
print("Caminho absoluto:", abspath)