import json
from pathlib import Path
from sys import argv

## Task: name, description, id, complete

tasks: list = []
amount: int = 0
todos_path: Path = Path("./db/todos.json")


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
  with open(todos_path, 'w+') as todos_file:
    todos_reader = csv.reader(todos_file)
    todos_writer = csv.writer(todos_file)
    
    for todo in todos_reader:
      if todo[0] == name:
        # print(todo)
        todos_writer.writerow([todo[0], todo[1], ~bool(todo[2])])
        
# complete("Coffee")
        
def todo_add(name, description):
  # global tasks
  global amount
  
  amount += 1
  task: dict[str, any]= {
    "name": name,
    "description": description,
    "complete": False,
    # "id": amount + 1
  }
  
  with open(todos_path, "a") as todos:
    todos.write(f"{task["name"]},{task["description"]},{task["complete"]}\n")
    
  # tasks.append(task)
  print(f"Task {task["name"]} is successfully added")

def todo_done():
  pass

def todo_rm():
  pass

def todo_view(name: str):   
  with open(todos_path, "r") as tasks:
    for task in tasks:
      if task["name"] == name: return task 

