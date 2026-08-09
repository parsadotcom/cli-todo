"""This module provides complete utility so user can complete a tasks"""

import json

from .config.pathes import todos_path


def complete(name):
    """This function mark tasks as completed"""

    with open(todos_path) as f:
        todos: list[dict[str, any]] = json.load(f)
        for i, todo in enumerate(todos):
            if todo["name"] == name:
                todo["complete"] = not todo["complete"]
                del todos[i]
                todos.append(todo)
                break
        json.dump(todos, f, indent=2)
