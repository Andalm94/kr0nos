import os
from .db import connect, add_task, list_tasks, delete_task

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def print_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return

    # Colores ANSI
    WHITE = "\033[97m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    RESET = "\033[0m"

    # encabezado con Crit más corto
    print(f"{'ID':<3} {'Description':<28} {'Date':<12} {'C':<5}")
    print("-" * 50)

    # filas
    for t in tasks:
        crit = t['criticity']
        if crit <= 5:
            color = WHITE
        elif crit <= 7:
            color = YELLOW
        else:
            color = RED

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
    print("==============================================\n")

def redraw(con):
    clear_screen()
    banner()
    print_tasks(list_tasks(con))

def main():
    con = connect()
    redraw(con)

    while True:
        cmd = input("> ").strip().split()
        if not cmd:
            continue

        if cmd[0] == "add" and len(cmd) >= 3:
            try:
                desc = " ".join(cmd[1:-1]).strip('"')
                crit = int(cmd[-1])
                add_task(con, desc, crit)
                redraw(con)
            except Exception as e:
                print("Error:", e)

        elif cmd[0] == "del" and len(cmd) == 2:
            try:
                delete_task(con, int(cmd[1]))
                redraw(con)
            except Exception as e:
                print("Error:", e)

        elif cmd[0] == "exit":
            break

        else:
            print("Invalid command.")
