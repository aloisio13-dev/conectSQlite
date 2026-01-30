import sqlite3
from pathlib import Path
from typing import List, Tuple

# Caminho absoluto para o banco na raiz do workspace
DB_PATH = Path(__file__).resolve().parent.parent / "pessoas.db"


# Verifica se o banco de dados existe antes de tentar conectar
if not DB_PATH.exists():
    print(f"O banco de dados {DB_PATH} não foi encontrado.")
    exit(1)


def get_connection(db_path: Path = DB_PATH) -> sqlite3.Connection:
    """Retorna uma conexão com o banco SQLite.

    Lança sqlite3.Error em caso de falha.
    """
    try:
        conn = sqlite3.connect(str(db_path))
        return conn
    except sqlite3.Error as e:
        print(f"Erro ao conectar no SQLite: {e}")
        raise


def init_db(conn: sqlite3.Connection) -> None:
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS pessoas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        idade INTEGER,
        altura REAL,
        peso REAL
    )
    """)
    conn.commit()


def populate_if_empty(conn: sqlite3.Connection) -> None:
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM pessoas")
    count = cursor.fetchone()[0]
    if count == 0:
        dados: List[Tuple[str, int, float, float]] = [
            ("Ana", 25, 1.65, 60),
            ("Bruno", 32, 1.80, 85),
            ("Carla", 19, 1.70, 55),
            ("Daniel", 45, 1.75, 92),
            ("Eduarda", 28, 1.60, 70),
            ("Felipe", 22, 1.78, 68),
            ("Gabriela", 35, 1.62, 72),
            ("Henrique", 40, 1.85, 88),
            ("Isabela", 30, 1.55, 50),
            ("João", 27, 1.72, 95),
            ("Karina", 21, 1.68, 58),
            ("Lucas", 18, 1.80, 75),
            ("Mariana", 33, 1.64, 65),
            ("Nicolas", 29, 1.90, 85),
            ("Olivia", 24, 1.58,29),          
            ("Sofia", 26, 1.66, 59),
        ]
        cursor.executemany(
            "INSERT INTO pessoas (nome, idade, altura, peso) VALUES     (?, ?, ?, ?)", dados
        )
        conn.commit()


def insert_data_from_sql_file(sql_file_path: Path = Path(__file__).resolve().parent.parent / 'pessoas.sql'):
    """Executa comandos SQL de um arquivo no banco de dados."""
    try:
        with open(sql_file_path, 'r') as file:
            sql_script = file.read()
        conn = get_connection()
        cursor = conn.cursor()
        cursor.executescript(sql_script)
        conn.commit()
        print("Dados inseridos com sucesso.")
    except sqlite3.Error as e:
        print(f"Erro ao inserir dados: {e}")
    finally:
        if conn:
            conn.close()


if __name__ == "__main__":
    conn = get_connection()
    init_db(conn)
    populate_if_empty(conn)
    conn.close()
    print(f"Banco inicializado em {DB_PATH}")
