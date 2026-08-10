"""You can view tasks with this function"""

import json

from .config.pathes import todos_path

"""This function allows users to view their todos based on todo's index and todo's name.

  Args:
    handle: It can be the name of a todo or its index
    
"""


def todo_view(handle: str | int):
    with open(todos_path, "r") as f:
        todos: list[dict[str, any]] = json.load(f)
        try:
            handle = int(handle)
        except Exception:  # noqa: BLE001, S110
            pass

        if type(handle) == str:
            for i, todo in enumerate(todos):
                if todo["name"] == handle:
                    return todo
        elif type(handle) == int:
            return todos[handle]
