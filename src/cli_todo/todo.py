"""The main module"""

from sys import argv

from .utils.add_todo import todo_add
from .utils.complete import complete
from .utils.reset import reset


# XXX: check 39
def todo():

    arguments: list[str] = argv[1:]
    print(arguments)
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
            # FIX: argumetns ain't meant to be here
            arguments: list[str] = argv[1:]
            return todo_view(arguments[0])

        case "reset":
            reset()

        case "complete":
            # FIX: argumetns ain't meant to be here
            arguments: list[str] = argv[1:0]
            print(arguments)
            complete(arguments[0])


# def option_parser(options: list[str], ):
# pass


def todo_done():
    pass


def todo_rm():
    pass


def todo_view(name: str):
    pass
