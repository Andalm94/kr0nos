import sqlite3, datetime
from pathlib import Path

DB_PATH = Path.home() / ".kr0nos" / "tasks.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS tasks(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  description TEXT NOT NULL,
  created_at TEXT NOT NULL,
  criticity INTEGER NOT NULL DEFAULT 1 CHECK (criticity BETWEEN 1 AND 10)
);
"""

def connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    con.execute(SCHEMA)
    con.commit()
    return con

def add_task(con, desc, crit):
    now = datetime.datetime.now().strftime("%d/%m/%Y")
    con.execute(
        "INSERT INTO tasks(description, created_at, criticity) VALUES(?,?,?)",
        (desc, now, crit)
    )
    con.commit()

def list_tasks(con):
    return con.execute(
        "SELECT * FROM tasks ORDER BY criticity DESC, id ASC"
    ).fetchall()

def update_task(con, task_id, column, new_value):
    if column not in ["description", "criticity"]:
        raise ValueError("Columna inválida")
    con.execute(f"UPDATE tasks SET {column}=? WHERE id=?", (new_value, task_id))
    con.commit()

def delete_task(con, task_id):
    con.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    con.commit()
