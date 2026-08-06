import json

from .amount import reset_amount
from .config.pathes import todos_path


def clear_todos() -> None:
  with open(todos_path, "w") as f:
    json.dump([], f)
    

def reset() -> None:
  reset_amount()
  clear_todos()
  