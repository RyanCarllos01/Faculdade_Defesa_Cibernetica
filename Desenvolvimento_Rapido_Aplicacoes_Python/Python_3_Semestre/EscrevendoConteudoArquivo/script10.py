# Nesses dois arquivos utilizaremos dois métodos para escrita

# Writelines

linhas = ["Conteúdo da primeira linha",
          "\nConteudo da segunda linha"]

arquivo_escrita = open("dados_writelines.txt", "w")
arquivo_escrita.writelines(linhas)
arquivo_escrita.close()