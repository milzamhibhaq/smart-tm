import os
import sqlite3

db = 'taskmanager.db'
path = os.path.abspath(db)
print('path', path)

if not os.path.exists(db):
    print('Database file not found')
else:
    conn = sqlite3.connect(db)
    cur = conn.cursor()
    cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = cur.fetchall()
    print('tables', tables)
    try:
        cur.execute('SELECT id, username, email FROM user LIMIT 5')
        users = cur.fetchall()
        print('users', users)
    except Exception as e:
        print('could not read user table:', e)
    finally:
        conn.close()
