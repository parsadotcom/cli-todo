"""This module lets you to find out if value is int or string"""

from typing import Any

"""This function lets you to check if a string includes int value

    Args: This is the value we want to evaluate

"""


def is_int(value: Any) -> bool:
    try:
        int(value)
        return True
    except Exception:  # noqa: BLE001
        str(value)
        return False
