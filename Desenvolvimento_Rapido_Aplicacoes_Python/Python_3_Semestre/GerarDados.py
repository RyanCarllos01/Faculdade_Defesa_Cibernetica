from faker import Faker
import psycopg2

# Gerador de dados fake em português do Brasil
fake = Faker('pt_BR')

# Conexão com o banco de dados
conn = psycopg2.connect(
     database="lojadb",
    host="localhost",        # servidor
    user="postgres",
    password="Femsa@femsa@24",  # senha do banco
    port="5432"              # porta padrão do PostgreSQL
)
cur = conn.cursor()

# Inserir 10 produtos fictícios
for _ in range(10):
    nome = fake.word()
    preco = round(fake.random_number(digits=5) / 100, 2)
    cur.execute("""
        INSERT INTO produto (nome, preco) VALUES (%s, %s)
    """, (nome, preco))


conn.commit()
print("Dados inseridos com sucesso!")
cur.close()
conn.close()
