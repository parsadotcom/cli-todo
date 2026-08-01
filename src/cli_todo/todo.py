from pathlib import Path
from sys import argv

## Task: name, description, id, complete

tasks: list = []
amount: int = 0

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
      # head += 1
      
      # if arguments[head] == "--name" : name: str = arguments[head + 1]; head += 2
      # if arguments[head] == "--description": description: str = arguments[head + 1]; head += 2
      # todo_add(name, description)
      
    case "view":
      todo_view(arguments[1])

      
def todo_add(name, description):
  # global tasks
  global amount
  
  amount += 1
  task: dict[str, any]= {
    "name": name,
    "description": description,
    "complete": False,
    "id": amount + 1
  }
  tasks.append(task)
  print(f"Task {task["name"]} is successfully added")

def todo_done():
  pass

def todo_rm():
  pass

def todo_view(id: int):   
  # return tasks[id]
  pass
  