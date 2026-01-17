# Quickstart Guide for CLI Todo Application

## Prerequisites
- Python 3.13+
- UV package manager

## Setup
1. Clone the repository
2. Navigate to the project directory
3. Install dependencies using UV:
   ```bash
   uv sync
   ```
4. Run the application:
   ```bash
   uv run python -m src.main
   ```

## Development Setup
1. Install dependencies:
   ```bash
   uv sync --dev
   ```
2. Run tests:
   ```bash
   uv run pytest
   ```
3. Run with coverage:
   ```bash
   uv run pytest --cov=src
   ```

## Basic Usage
1. Launch the application:
   ```bash
   uv run python -m src.main
   ```
2. From the menu, select options to:
   - Add a new task
   - View all tasks
   - Update an existing task
   - Delete a task
   - Toggle task completion status

## Project Structure
- `src/models.py`: Task data model
- `src/storage.py`: In-memory storage implementation
- `src/cli.py`: Command-line interface
- `src/main.py`: Application entry point
- `tests/`: Unit and integration tests
- `pyproject.toml`: Project configuration and dependencies