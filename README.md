# A Simple CLI issue tracker

## Overview

This issue tracker provides the capability to create and manage tasks using the command-line.

## Goal

Developers really need to keep and manage their ideas and tasks during the development process. This CLI tool will act as something like github issues but in a local environment. 

## Release Info

The project is not completed yet, and it's not ready for launch. After more upgrades and adding new features you can expect for a great CLI tool from this repo.


## Commands 

### Creating Todos

You can simply create new tasks using this command.
``` bash
  > todo add --name "Coffee" --description "Make a coffee for yourself"
```


### Completing Todos

You can mark a task as completed using the command below.
``` bash
  > todo complete "Coffee"
```

You can also use the todo's index.
``` bash
  > todo complete 2
```

### Removing Todos

You can remove a tasks simply by this command.
```bash
  > todo rm "Coffee"
```

And likewise you can use its index.
```bash
  > todo rm 2
```

### Viewing Todos

You can inspect tasks using this command.
```bash
  > todo view "Coffee"
```

And likewis you can use its index to inspect.
```bash
  > todo view 2
```

## Known Issues

  - First problem is that indexes are super hard to work with, It will be solved later.
  - The add command mustn't require two long options `--name` and `--description` just to add another task.


## Vision

More features will be added for until the MVP, I want a sophisticated, easy-to-use tool for developers.
