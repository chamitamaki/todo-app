# init_db.py
import sqlite3

conn = sqlite3.connect("db.sqlite3")
cursor = conn.cursor()

# SQL文を実行してテーブルを作成
cursor.execute("""
CREATE TABLE tasks (
               id INTEGER PRIMARY KEY,
               content TEXT NOT NULL,
               status INTEGER NOT NULL
                );
""")
conn.commit()
conn.close()