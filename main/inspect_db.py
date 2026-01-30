import sqlite3
from pathlib import Path
DB = Path(__file__).resolve().parent.parent / 'pessoas.db'
conn = sqlite3.connect(str(DB))
cur = conn.cursor()

print('PRAGMA foreign_keys =', cur.execute('PRAGMA foreign_keys').fetchone())

cur.execute("SELECT name, type, sql FROM sqlite_master WHERE type IN ('view','trigger')")
rows = cur.fetchall()
print('\nViews/Triggers:')
for r in rows:
    print(r)

cur.execute("SELECT name, sql FROM sqlite_master WHERE type='table'")
print('\nTables (sql):')
for t in cur.fetchall():
    print(t)

conn.close()