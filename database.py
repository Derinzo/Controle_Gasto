import sqlite3

def conectar():
    conn = sqlite3.connect("gastos.db")
    conn.row_factory = sqlite3.Row  # permite acessar colunas pelo nome
    return conn

def criar_tabelas():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS categorias (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL UNIQUE
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transacoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            descricao TEXT NOT NULL,
            valor REAL NOT NULL,
            tipo TEXT NOT NULL CHECK(tipo IN ('receita', 'gasto')),
            categoria_id INTEGER,
            data TEXT NOT NULL,
            FOREIGN KEY (categoria_id) REFERENCES categorias(id)
        )
    """)

    conn.commit()
    conn.close()

def adicionar_categoria(nome):
    conn = conectar()
    conn.execute("INSERT INTO categorias (nome) VALUES (?)", (nome,))
    conn.commit()
    conn.close()

def adicionar_transacao(descricao, valor, tipo, categoria_id, data):
    conn = conectar()
    conn.execute(
        "INSERT INTO transacoes (descricao, valor, tipo, categoria_id, data) VALUES (?, ?, ?, ?, ?)",
        (descricao, valor, tipo, categoria_id, data)
    )
    conn.commit()
    conn.close()

def listar_transacoes():
    conn = conectar()
    linhas = conn.execute("""
        SELECT transacoes.id, transacoes.descricao, transacoes.valor,
               transacoes.tipo, categorias.nome AS categoria, transacoes.data
        FROM transacoes
        LEFT JOIN categorias ON transacoes.categoria_id = categorias.id
        ORDER BY transacoes.data DESC
    """).fetchall()
    conn.close()
    return linhas

def deletar_transacao(id_transacao):
    conn = conectar()
    conn.execute("DELETE FROM transacoes WHERE id = ?", (id_transacao,))
    conn.commit()
    conn.close()

def calcular_saldo():
    conn = conectar()
    
    receitas = conn.execute("SELECT SUM(valor) FROM transacoes WHERE tipo = ?", ("receita",)).fetchone()
    total_receitas = receitas[0] or 0
    
    gastos = conn.execute("SELECT SUM(valor) FROM transacoes WHERE tipo = ?", ("gasto",)).fetchone()
    total_gastos = gastos[0] or 0
    
    conn.close()
    
    saldo = total_receitas- total_gastos
    return saldo

def quantidade_transacao():
    conn = conectar()
    quantidade = conn.execute("SELECT COUNT(id) FROM transacoes").fetchone()
    total_quantidade = quantidade[0]
    conn.close()
    return total_quantidade

