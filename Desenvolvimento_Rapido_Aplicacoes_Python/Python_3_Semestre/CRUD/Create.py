import psycopg2

# Conexão com o banco
conn = psycopg2.connect(
    host = 'localhost',
    database = 'postgresDB',
    user = 'admin',
    password = 'admin123'
)

# Criação de cursor
cursor = conn.cursor()

# Criação da tabela AGENDA (se não existir)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS public."AGENDA"
    (
        id integer NOT NULL,
        nome text COLLATE pg_catalog."default" NOT NULL,
        telefone char(12) COLLATE pg_catalog."default" NOT NULL
    )
    TABLESPACE pg_default;
    ALTER TABLE public."AGENDA"
        OWNER to admin;
""")

# Inserção de dados na tabela
cursor.execute("""
    INSERT INTO public."AGENDA"(id, nome, telefone)
    VALUES (1, 'teste 1', '82199999999');
""")

# Inserir outro registro na tabela
cursor.execute("""
INSERT INTO public."AGENDA" (id, nome, telefone)
VALUES (2, 'teste 2', '02188888888');
""")
conn.commit()

# Ler os dados da tabela
cursor.execute("""
SELECT id, nome, telefone FROM public."AGENDA";
""")
rows = cursor.fetchall()
for row in rows:
    print(f"ID: {row[0]}, Nome: {row[1]}, Telefone: {row[2]}")

conn.commit()

# Fechar a conexão
cursor.close()
conn.close()


