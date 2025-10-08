import os
import json
import shutil
from pathlib import Path
from datetime import datetime
import sqlite3
from .db import add_task, list_tasks, delete_tasks

CONFIG_PATH = Path.home() / ".kr0nos" / "config.json"


def get_db_path():
    """Devuelve la ruta actual de la base de datos según config.json o default."""
    if CONFIG_PATH.exists():
        with open(CONFIG_PATH, "r") as f:
            cfg = json.load(f)
        path = Path(cfg.get("db_path", Path.home() / ".kr0nos" / "tasks.db"))
    else:
        path = Path.home() / ".kr0nos" / "tasks.db"
    return Path(path)


def set_db_path(new_path: Path):
    """Actualiza el archivo de configuración con la nueva ruta."""
    CONFIG_PATH.parent.mkdir(exist_ok=True)
    with open(CONFIG_PATH, "w") as f:
        json.dump({"db_path": str(new_path)}, f)


def connect():
    """Conecta usando la ruta actual de config.json."""
    db_path = get_db_path()
    db_path.parent.mkdir(exist_ok=True)
    con = sqlite3.connect(db_path)
    con.row_factory = sqlite3.Row
    return con


def ensure_db(first_run: bool = False):
    """Crea la base de datos y las tablas si no existe o está incompleta.
    Si first_run=True, agrega las tareas de ejemplo iniciales.
    """
    db_path = get_db_path()
    db_path.parent.mkdir(exist_ok=True)
    con = sqlite3.connect(db_path)
    cur = con.cursor()

    # verificar si existe la tabla 'tasks'
    cur.execute("""
        SELECT name FROM sqlite_master WHERE type='table' AND name='tasks';
    """)
    table_exists = cur.fetchone() is not None

    if not table_exists:
        cur.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT NOT NULL,
            created_at TEXT NOT NULL,
            criticity INTEGER DEFAULT 0
        );
        """)

        if first_run:
            today = datetime.now().strftime("%d/%m/%Y")
            cur.executemany("""
            INSERT INTO tasks (description, created_at, criticity)
            VALUES (?, ?, ?);
            """, [
                ("Delete this task", today, 6),
                ("Add a new task like this", today, 5),
            ])

        con.commit()

    con.close()


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def print_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return

    WHITE, YELLOW, RED, RESET = "\033[97m", "\033[93m", "\033[91m", "\033[0m"
    print(f"{'ID':<3} {'Description':<28} {'Date':<12} {'C':<5}")
    print("-" * 50)

    for t in tasks:
        crit = t['criticity']
        color = WHITE if crit <= 5 else YELLOW if crit <= 7 else RED
        print(color + f"{t['id']:<3} {t['description']:<28} {t['created_at']:<12} {crit:<5}" + RESET)


def banner():
    print(r"""
+=============================================+
|                  Kr0nos                     |
|          Titan of time… use it wisely.      |
+=============================================+
""")
    print("Commands:")
    print("add [desc] [crit]---------> Add a new task")
    print("del [id] -----------------> Delete a task")
    print("reset --------------------> Reset database")
    print("set_path [ruta] ----------> Move database")
    print("exit ---------------------> Exit")
    print("==============================================\n")


def redraw(con):
    clear_screen()
    banner()
    print_tasks(list_tasks(con))


def main():
    ensure_db(first_run=True)
    con = connect()
    redraw(con)

    while True:
        cmd = input("> ").strip().split()
        if not cmd:
            continue

        if cmd[0].lower() == "add" and len(cmd) >= 3:
            try:
                desc = " ".join(cmd[1:-1]).strip('"')
                crit = cmd[-1]
                add_task(con, desc, crit)
                redraw(con)
            except Exception as e:
                print("Error:", e)

        elif cmd[0].lower() == "del" and len(cmd) >= 2:
            try:
                ids = [int(x) for x in cmd[1:]]
                delete_tasks(con, ids)
                redraw(con)
            except Exception as e:
                print("Error:", e)

        elif cmd[0].lower() == "reset":
            try:
                cur = con.cursor()
                cur.execute("DROP TABLE IF EXISTS tasks;")
                con.commit()
                con.close()
                ensure_db()
                con = connect()
                redraw(con)
                print("Database reset successfully.")
            except Exception as e:
                print("Error resetting database:", e)

        elif cmd[0].lower() == "set_path" and len(cmd) == 2:
            try:
                new_path = Path(cmd[1]).expanduser().resolve()
                if new_path.is_dir():
                    new_path = new_path / "tasks.db"
                new_path.parent.mkdir(exist_ok=True)

                con.close()
                import gc
                gc.collect()
                
                old_path = get_db_path()
                if old_path.exists():
                    shutil.move(str(old_path), str(new_path))
                else:
                    print("No existing database found. Creating new one at target path.")

                set_db_path(new_path)
                con.close()
                con = sqlite3.connect(new_path)
                con.row_factory = sqlite3.Row
                ensure_db()
                redraw(con)
                print(f"Database moved from {old_path} to {new_path}")
            except Exception as e:
                print("Error setting path:", e)

        elif cmd[0].lower() == "show_path":
            try:
                current_path = get_db_path()
                print(f"Current database path: {current_path}")
            except Exception as e:
                print("Error showing database path:", e)

        elif cmd[0].lower() == "exit":
            break

        else:
            print("Invalid command.")
