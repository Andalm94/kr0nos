import shutil
import math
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

def get_db_path():
    appdata = Path.home() / ".kr0nos"
    db_path = appdata / "tasks.db"
    if not db_path.exists():
        appdata.mkdir(exist_ok=True)
        src = Path(getattr(sys, '_MEIPASS', Path(__file__).parent)) / "assets" / "tasks.db"
        shutil.copy(src, db_path)
    return db_path

def connect():
    return sqlite3.connect(get_db_path())

def add_task(con, desc, crit):
    if len(desc) > 26:
        desc = desc[:26]

    # Validate and sanitize criticity input
    try:
        crit = float(crit)
        crit = math.floor(crit)
        crit = int(crit)
    except Exception:
        print("Invalid Criticity value. It must be an integer between 1 and 10.")
        return

    # Normalize criticity to be within 1-10
    if crit < 1:
        crit = 1
    elif crit > 10:
        crit = 10

    now = datetime.datetime.now().strftime("%d/%m/%Y")
    con.execute(
        "INSERT INTO tasks(description, created_at, criticity) VALUES(?,?,?)",
        (desc, now, int(crit))
    )
    con.commit()

def list_tasks(con):
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    cur.execute("SELECT id, description, created_at, criticity FROM tasks ORDER BY criticity DESC, id ASC;")
    return cur.fetchall()


def delete_tasks(con, task_ids):
    placeholders = ",".join("?" * len(task_ids))
    query = f"DELETE FROM tasks WHERE id IN ({placeholders})"
    con.execute(query, task_ids)
    con.commit()
