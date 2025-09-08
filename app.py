from flask import Flask, render_template, request, redirect
from flask import url_for
import sqlite3


app = Flask(__name__)
todos = ["設計書を読む", "Linux研修の復習"]


@app.route('/add', methods=['POST'])
def add():
    task_content = request.form['content']
    conn = sqlite3.connect("db.sqlite3")
    conn.execute("INSERT INTO tasks (content, status) VALUES (?, ?)", (task_content, 0))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/')
def index():
    conn = sqlite3.connect("db.sqlite3")
    # SELECT文でtasksテーブルから全データを取得
    tasks = conn.execute('SELECT * FROM tasks').fetchall()
    conn.close()
    return render_template('index.html', todos=tasks)

@app.route('/complete/<int:task_id>', methods=['POST'])
def complete(task_id):
    conn = sqlite3.connect("db.sqlite3")
    conn.execute("UPDATE tasks SET status = 1 WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))