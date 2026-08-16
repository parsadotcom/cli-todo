"""The main module"""

from sys import argv

from .utils.add_todo import todo_add
from .utils.complete import complete
from .utils.reset import reset
from .utils.todo_rm import todo_rm
from .utils.todo_view import todo_view


# TODO: check if todo_rm works fine with the database
# It should decrease amount if it deletes something 
def todo():
    arguments: list[str] = argv[1:]
    head: int = 0

    match arguments[head]:
        case "add":
            options_data: dict[str, any] = {"--name": None, "--description": None}
            options = ["--name", "--description"]

            for option in options:
                head += 1
                if arguments[head] == option:
                    options_data[option] = arguments[head + 1]
                    head += 1

            todo_add(options_data["--name"], options_data["--description"])

        case "view":
            print(todo_view(arguments[1]))

        case "reset":
            print(reset())

        case "complete":
            print(complete(arguments[1]))

        case "rm":
            print(todo_rm(arguments[1]))