"""TaskFlow — gestionnaire de tâches en ligne de commande."""
import json
import sys
from pathlib import Path

DATA_FILE = Path("tasks.json")


def load_tasks():
    if not DATA_FILE.exists():
        return []
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def save_tasks(tasks):
    DATA_FILE.write_text(json.dumps(tasks, indent=2, ensure_ascii=False), encoding="utf-8")


def add_task(title):
    tasks = load_tasks()
    tasks.append({"id": len(tasks) + 1, "title": title, "done": False})
    save_tasks(tasks)
    print(f"Tâche ajoutée : {title}")


def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("Aucune tâche.")
        return
    for t in tasks:
        status = "✓" if t["done"] else " "
        print(f"[{status}] {t['id']}. {t['title']}")


def complete_task(task_id):
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            save_tasks(tasks)
            print(f"Tâche {task_id} terminée.")
            return
    print(f"Tâche {task_id} introuvable.")

def delete_task(task_id):
    tasks = load_tasks()
    new_tasks = [t for t in tasks if t["id"] != task_id]
    if len(new_tasks) == len(tasks):
        print(f"Tâche {task_id} introuvable.")
        return
    save_tasks(new_tasks)
    print(f"Tâche {task_id} supprimée.")


def main():
    if len(sys.argv) < 2:
        print("Usage: python taskflow.py <add|list|done> [args]")
        return
    command = sys.argv[1]
    if command == "add" and len(sys.argv) >= 3:
        add_task(" ".join(sys.argv[2:]))
    elif command == "list":
        list_tasks()
    elif command == "done" and len(sys.argv) >= 3:
        complete_task(int(sys.argv[2]))
    elif command == "delete" and len(sys.argv) >= 3:
        delete_task(int(sys.argv[2]))
    else:
        print("Commande inconnue.")


if __name__ == "__main__":
    main()