import json

from .amount import amount, increase_amount
from .config.pathes import todos_path


def write_todo(todo: dict[str, any]) -> bool:
    all_todos: list = []
    with open(todos_path, "r") as f:
        todos: dict[str, any] = json.load(f)
        todos.append(todo)
        all_todos = todos

    with open(todos_path, "w") as f:
        json.dump(all_todos, f, indent=2, ensure_ascii=True)


# def format_todo(name: str, description: str):
# pass


def todo_add(name, description):
    increase_amount()
    todo: dict[str, any] = {
        "id": amount(),
        "name": name,
        "description": description,
        "complete": False,
    }

    write_todo(todo)
    print(f"todo {name} is successfully added")
