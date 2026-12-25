# To-Do CLI

A Python command-line to-do application that uses JSON for persistent task storage.

## Features

- Add new tasks.
- View existing tasks.
- Mark tasks as completed.
- Delete tasks.
- Maintain stable task IDs after deletion.
- Validate task data before loading.
- Save data using atomic file replacement.
- Roll back changes when saving fails.
- Store task data in a JSON file.

## Requirements

- Python 3.10 or later.
- No external dependencies required.

## Installation

Clone the repository:

```bash
git clone https://github.com/Scharverh/todo-cli.git
```

Navigate into the project:

```bash
cd todo-cli
```

Run the application:

```bash
python todo.py
```

## Data Storage

The application stores tasks in `TODO_LIST.txt` using JSON.

The data file is created automatically if it does not exist.

## License

This project is licensed under the MIT License.