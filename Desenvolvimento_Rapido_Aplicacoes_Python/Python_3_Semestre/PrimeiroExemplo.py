import os

arquivo1 = open ("dados1.txt",'w', encoding='utf-8') # esse w cria o arquivo caso não exista, e se existir ele apaga o arquivo e cria vazio
print (os.path.abspath(arquivo1.name)) # mostra o caminho do arquivo no computador

arquivo1.write("Ola mundo") # escreve essa mensagem dentro do arquivo 

print(os.path.relpath(arquivo1.name)) # mostra o caminho relativo ao diretório atual 
print (arquivo1) # mostra o objeto do arquivo na memória, não o conteúdo 

arquivo1.close()