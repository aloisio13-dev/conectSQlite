import sqlite3
import shutil
from pathlib import Path
from datetime import datetime

DB = Path(__file__).resolve().parent.parent / "pessoas.db"


def make_backup(db_path: Path) -> Path:
    now = datetime.now().strftime("%Y%m%dT%H%M%S")
    bak = db_path.with_name(f"{db_path.stem}.db.bak.{now}")
    shutil.copy2(db_path, bak)
    return bak


def _connect_with_settings(db_path: Path, timeout: int = 30):
    # timeout em segundos
    conn = sqlite3.connect(str(db_path), timeout=timeout)
    cur = conn.cursor()
    # Aumentar busy timeout via pragma para ser resiliente a locks curtos
    cur.execute("PRAGMA busy_timeout = 30000")
    return conn, cur


def migrate(db_path: Path) -> None:
    if not db_path.exists():
        print(f"Arquivo de banco não encontrado: {db_path}")
        return

    bak = make_backup(db_path)
    print(f"Backup criado em: {bak}")

    # Tentativas com ajuste de PRAGMA para lidar com WAL/locks
    attempts = 3
    for attempt in range(1, attempts + 1):
        try:
            conn, cur = _connect_with_settings(db_path, timeout=30)

            # Forçar checkpoint caso esteja em WAL
            cur.execute("PRAGMA journal_mode")
            jm = cur.fetchone()[0]
            print("journal_mode atual:", jm)
            if jm and jm.lower() == 'wal':
                try:
                    cur.execute("PRAGMA wal_checkpoint(TRUNCATE)")
                    print("WAL checkpoint executado.")
                except Exception as e:
                    print("Erro no checkpoint WAL:", e)

            # Verifica colunas
            cur.execute("PRAGMA table_info(pessoas)")
            cols = [row[1] for row in cur.fetchall()]
            print("Colunas atuais:", cols)

            if "nome " not in cols:
                print("Nenhuma coluna com nome 'nome ' encontrada. Nada a fazer.")
                conn.close()
                return

            # Identifica views que referenciam 'pessoas' e armazena para recriar depois
            cur.execute("SELECT name, sql FROM sqlite_master WHERE type='view' AND sql LIKE '%pessoas%'")
            views = cur.fetchall()
            views_to_recreate = []
            if views:
                print('Views que referenciam pessoas:', [v[0] for v in views])
                for name, sql in views:
                    # Armazena SQL original e a versão corrigida (substituindo "nome " por "nome")
                    corrected_sql = sql.replace('"nome "', '"nome"')
                    views_to_recreate.append((name, corrected_sql))
                    cur.execute(f'DROP VIEW IF EXISTS "{name}"')
                print('Views temporariamente dropadas.')

            cur.execute("BEGIN")

            # Criar nova tabela com esquema correto
            cur.execute("""
            CREATE TABLE IF NOT EXISTS pessoas_new (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT,
                idade INTEGER,
                altura REAL,
                peso REAL
            )
            """)

            # Copiar dados: usar TRIM para remover espaços no nome
            cur.execute(
                "INSERT INTO pessoas_new (id, nome, idade, altura, peso)"
                " SELECT id, TRIM(\"nome \"), idade, altura, peso FROM pessoas"
            )


            # Verificar contagem
            cur.execute("SELECT COUNT(*) FROM pessoas")
            old_count = cur.fetchone()[0]
            cur.execute("SELECT COUNT(*) FROM pessoas_new")
            new_count = cur.fetchone()[0]
            print(f"Linhas originais: {old_count}, copiadas: {new_count}")

            # Substituir tabela
            cur.execute("DROP TABLE pessoas")
            cur.execute("ALTER TABLE pessoas_new RENAME TO pessoas")

            conn.commit()
            print("Migração concluída com sucesso.")

            # Recriar views (se existirem), usando SQL corrigido
            if views_to_recreate:
                for name, corrected_sql in views_to_recreate:
                    try:
                        cur.execute(corrected_sql)
                        print(f'Recreated view {name}')
                    except Exception as e:
                        print(f'Falha ao recriar view {name}:', e)

            # Mostrar resultado
            cur.execute('PRAGMA table_info(pessoas)')
            print('PRAGMA table_info(pessoas):')
            for row in cur.fetchall():
                print(row)

            print('\nPrimeiras 10 linhas:')
            cur.execute('SELECT id, nome, idade, altura, peso FROM pessoas LIMIT 10')
            for r in cur.fetchall():
                print(r)

            conn.close()
            return

        except sqlite3.OperationalError as e:
            print(f"Tentativa {attempt}/{attempts} - OperationalError: {e}")
            if attempt == attempts:
                print("Falha após várias tentativas devido a locks no DB. Por favor, feche qualquer aplicativo que esteja usando o arquivo 'pessoas.db' (DB Browser, extensões do VSCode, etc.) e execute novamente.")
                # Restaurar backup por segurança
                shutil.copy2(bak, db_path)
                print('Backup restaurado.')
                return
        except Exception as e:
            print('Erro durante a migração:', e)
            # Restaurar backup por segurança
            shutil.copy2(bak, db_path)
            print('Backup restaurado.')
            return
        finally:
            try:
                conn.close()
            except Exception:
                pass


if __name__ == '__main__':
    migrate(DB)

if __name__ == '__main__':
    migrate(DB)
