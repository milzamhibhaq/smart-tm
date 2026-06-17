import os
import sqlite3

DB_PATH = os.path.join('instance', 'taskmanager.db')
print('Using DB:', os.path.abspath(DB_PATH))

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

username = 'admin'
email = 'admin@gmail.com'
password = '123'

# Ensure table exists
cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='user'")
if not cur.fetchone():
    print('User table not found. Aborting.')
else:
    cur.execute('SELECT id FROM user WHERE email=?', (email,))
    if cur.fetchone():
        print('User already exists:', email)
    else:
        cur.execute(
            'INSERT INTO user (username, email, password) VALUES (?,?,?)',
            (username, email, password)
        )
        conn.commit()
        print('Inserted user:', email)

    cur.execute('SELECT id, username, email FROM user WHERE email=?', (email,))
    rows = cur.fetchall()
    print('Found rows:', rows)

conn.close()
