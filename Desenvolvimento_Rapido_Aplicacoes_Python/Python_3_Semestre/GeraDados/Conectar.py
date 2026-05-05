import psycopg2

# Criar conexão
conexao = psycopg2.connect(
    database='postgresDB',
    user='admin',
    password='admin123',
    host='127.0.0.1', # ip local da máquina
    port='5432'
)

print("Conexão com o Banco de Dados aberta com sucesso!")

# Criação do cursor
meu_cursor = conexao.cursor()
