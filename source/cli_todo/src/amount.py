import json

from config.pathes import amount_path


def amount() -> int:
  with open(amount_path, "r") as f:
    return json.load(f)[0]["amount"]

def change_amount(offset: int):
  amount: int
  
  with open(amount_path, "r") as f:
    amount = json.load(f)[0]["amount"]
  
  with open(amount_path, "w") as f:
    json.dump([
      {
        "amount": amount + offset
      }
    ],f, indent=2)  
    
def increase_amount():
  change_amount(1)
  
def decrease_amount():
  if amount() > 0: change_amount(-1)

def reset_amount() -> None:
  set_amount(0)

def set_amount(new_amount: int) -> None:
  with open(amount_path, "w") as f:
    json.dump([
      {
        "amount": 0
      }
    ], f, indent=2)