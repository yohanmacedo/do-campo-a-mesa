import sqlite3

conexao = sqlite3.connect("loja.db")
cursor = conexao.cursor()

cursor.execute("""
    CREATE TABLE produtos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        preco REAL NOT NULL,
        unidade TEXT NOT NULL,
        categoria TEXT NOT NULL,
        descricao TEXT,
        usuario_id INTEGER NOT NULL REFERENCES usuarios(id)
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS categorias (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL UNIQUE
    )
""")

CATEGORIAS = ["Verduras", "Legumes", "Raízes", "Frutas", "Ovos e laticínios", "Doces e mel"]

for nome in CATEGORIAS:
    cursor.execute("INSERT OR IGNORE INTO categorias (nome) VALUES (?)", (nome,))

conexao.commit()
conexao.close()