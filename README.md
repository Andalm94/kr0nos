# Kr0nos ⏳  
**Titan of time… use it wisely.**

A minimalist command-line task manager built in Python, following the **KISS principle** — Keep It Simple, Stupid.  
No dependencies, no complexity, just efficient time management in your terminal.

---

## 🧩 Overview
Kr0nos helps you manage tasks directly from your console.  
Data is stored locally in a lightweight SQLite database, with simple commands for adding, deleting, and organizing tasks.

---

## ⚙️ Features
| Command | Description | Example |
|----------|-------------|----------|
| `add [desc] [crit]` | Add a new task with a criticity level (1–10). | `add "Write documentation" 8` |
| `del [id ...]` | Delete one or multiple tasks. | `del 1 3 5` |
| `reset` | Recreate the database with two demo tasks. | `reset` |
| `set_path [path]` | Move the database to a new location. | `set_path C:\Users\user_example\Desktop\tasks.db` |
| `show_path` | Display the current database path. |  |
| `q` | Quit Kr0nos. |  |


---

## 💾 Data Location
By default, Kr0nos stores data in:
```plaintext
C:\Users\<user>\.kr0nos\tasks.db
```

## ⬇️ Download

You can download the latest stable version of **Kr0nos** here:
➡️ [**Download Kr0nos v1.0.0 (.exe)**](https://github.com/<your-user>/kr0nos/releases/latest/download/kr0nos.exe)
Once downloaded, simply double-click `kr0nos.exe` or run it from your terminal.

