import sqlite3

conn = sqlite3.connect("tracker.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    status TEXT NOT NULL
)
""")
cur.execute("INSERT INTO tasks (title, status) VALUES (?, ?)", ("Build CRUD demo", "open"))
cur.execute("UPDATE tasks SET status = ? WHERE title = ?", ("done", "Build CRUD demo"))
conn.commit()

rows = cur.execute("SELECT id, title, status FROM tasks WHERE status = ?", ("done",)).fetchall()
print(rows)
conn.close()