import sys
from pathlib import Path

# Garantir que a raiz do workspace esteja no sys.path para importar main.app
sys.path.append(str(Path(__file__).resolve().parent.parent))
from main import app

def main():
    conn = app.get_connection()
    cur = conn.cursor()

    cur.execute('PRAGMA table_info(pessoas)')
    schema = cur.fetchall()
    print('PRAGMA table_info(pessoas):')
    for col in schema:
        print(col)

    print('\nPrimeiras 5 linhas (usando a coluna com espaço no nome):')
    cur.execute('SELECT id, "nome ", idade, altura, peso FROM pessoas LIMIT 5')
    rows = cur.fetchall()
    for r in rows:
        print(r)

    conn.close()

if __name__ == '__main__':
    main()
