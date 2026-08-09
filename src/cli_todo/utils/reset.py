"""This module provides simple utilities for reseting the entire application."""

import json

from .amount import reset_amount
from .config.pathes import todos_path


def clear_todos() -> None:
    """This function remove all the todos from the database.

    No parameter.

    No return value.
    """
    with open(todos_path, "w") as f:
        json.dump([], f)


def reset() -> None:
    """This function remove all the todos from the database and set amount to zero."""
    reset_amount()
    clear_todos()
