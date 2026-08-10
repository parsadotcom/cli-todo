"""This module provides complete utility so user can complete a tasks"""

import json

from .config.pathes import todos_path


def complete(name):
    """This function mark tasks as completed"""
    todos: list[dict[str, any]]
    with open(todos_path, "r") as f:
        todos = json.load(f)

    with open(todos_path, "w+") as f:
        for i, todo in enumerate(todos):
            if todo["name"] == name:
                todo["complete"] = not todo["complete"]
                del todos[i]
                todos.append(todo)
                break
        json.dump(todos, f, indent=2)
