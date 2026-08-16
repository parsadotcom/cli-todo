"""This module lets you to remove todos"""

import json
from typing import Any

from ..lib.type_check import is_int
from .amount import decrease_amount
from .config.pathes import todos_path

"""This function lets you to remove todos
    
    Args:
        - handle: It can be the name of a todo or it's index

  
"""


def todo_rm(handle: str | int) -> None:
    todos: list[dict[str, Any]]
    with open(todos_path, "r") as f:
        todos = json.load(f)

    with open(todos_path, "w") as f:
        if is_int(handle) and todos[handle]: 
            del todos[handle]
            decrease_amount()
        else:
            for i, todo in enumerate(todos):
                if todo["name"] == handle:
                    del todos[i]
                    decrease_amount()
                    break
        json.dump(todos, f, indent=2)

# BUG: There is a but in this code, add try catch to prevent the crash