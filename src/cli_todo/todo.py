import json
from pathlib import Path
from sys import argv

## todo: name, description, id, complete

todos: list = []
todos_path: Path = Path("./db/todos.json")
amount_path: Path = Path("./db/amount.json")

def todo():
  
  arguments: list[str] = argv[1:]
  head: int = 0 
  print(arguments)
  
  match arguments[head]:
    case "add":
      options_data: dict[str,any] = {
        "--name": None,
        "--description": None
      }
      options = ["--name", "--description"]
      
      
      for option in options:
        head += 1
        if arguments[head] == option: options_data[option] = arguments[head + 1]; head += 1
         
      todo_add(options_data["--name"], options_data["--description"])
      
    case "view":
      arguments: list[str] = argv[1:]
      return todo_view(arguments[0])

# def option_parser(options: list[str], ):
  # pass
      
def complete(name):
  pass
  # with open(todos_path, 'w+') as todos_file:
    # todos_reader = csv.reader(todos_file)
    # todos_writer = csv.writer(todos_file)
    
    # for todo in todos_reader:
    #   if todo[0] == name:
    #     # print(todo)
    #     todos_writer.writerow([todo[0], todo[1], ~bool(todo[2])])
        
# complete("Coffee")

def write_todo(todo: dict[str,any]) -> bool:
  all_todos: list = []
  with open(todos_path, "r") as f:
    todos: dict[str,any] = json.load(f)
    todos.append(todo)
    all_todos = todos
    
  with open(todos_path, "w") as f:
    json.dump(all_todos, f, indent=2, ensure_ascii=True)

# write_todo({
#   "name": "Coffee",
#   "des": "Drink a cup of coffee"
# })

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

# increase_amount()
decrease_amount()
print(amount())
def todo_add(name, description):
  # global todos
  
  todo: dict[str, any]= {
    "id": amount,
    "name": name,
    "description": description,
    "complete": False,
  }
  
  write_todo(todo)

  print(f"todo {todo["name"]} is successfully added")

def todo_done():
  pass

def todo_rm():
  pass

def todo_view(name: str):   
  with open(todos_path, "r") as todos:
    for todo in todos:
      if todo["name"] == name: return todo 

