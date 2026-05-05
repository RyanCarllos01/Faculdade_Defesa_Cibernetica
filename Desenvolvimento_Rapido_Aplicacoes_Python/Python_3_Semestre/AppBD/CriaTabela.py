import psycopg2
conexao = psycopg2.connect(
    database="lojadb",
    host="localhost",        # servidor
    user="postgres",
    password="Femsa@femsa@24",  # senha do banco
    port="5432"              # porta padrão do PostgreSQL
)
print("Conexão com o Banco de Dados aberta com sucesso")

# Criação do cursor
meu_cursor = conexao.cursor()

if __name__ == '__main__':
    # Criação da tabela
    meu_cursor.execute('''
        CREATE TABLE IF NOT EXISTS PRODUTO (
            CODIGO SERIAL PRIMARY KEY,
            NOME VARCHAR(100) NOT NULL,
            PRECO NUMERIC(10, 2) NOT NULL
        );
    ''')

    # just in case
    conexao.commit()
    print("Tabela criada com sucesso!")
    conexao.close()
