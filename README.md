# CLI Todo Application

A command-line Todo application with in-memory storage that allows users to add, view, update, delete, and mark tasks as complete.

## Features

- Add new tasks with title and optional description
- View all tasks with their status
- Update existing tasks
- Delete tasks with confirmation
- Mark tasks as complete/incomplete

## Requirements

- Python 3.13+
- UV package manager

## Installation

1. Clone the repository
2. Install dependencies using UV:
   ```bash
   uv sync
   ```

## Usage

Run the application:
```bash
uv run python -m src.main
```

The application provides an interactive menu with the following options:
1. Add Task - Create a new task with a title and optional description
2. View All Tasks - Display all tasks with their ID, title, status, and description
3. Update Task - Modify an existing task's title or description
4. Delete Task - Remove a task after confirmation
5. Toggle Task Status - Change a task's status between pending and completed
6. Exit - Quit the application

## Development

Install development dependencies:
```bash
uv sync --dev
```

Run tests:
```bash
uv run pytest
```

Run with coverage:
```bash
uv run pytest --cov=src
```