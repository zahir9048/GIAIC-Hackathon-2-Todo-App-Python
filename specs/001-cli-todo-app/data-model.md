# Data Model for CLI Todo Application

## Task Entity

### Fields
- **id** (int): Unique identifier for the task, auto-incrementing
- **title** (str): Task title, required, 1-200 characters
- **description** (str): Optional task description, max 1000 characters
- **status** (str): Task status, either "pending" or "completed", defaults to "pending"
- **created_at** (datetime): Timestamp of when the task was created, defaults to current time

### Validation Rules
- **title**: Required, 1-200 characters, cannot be empty or whitespace-only
- **description**: Optional, max 1000 characters if provided
- **status**: Must be either "pending" or "completed", case-sensitive
- **id**: Must be unique within the application session

### State Transitions
- **Initial State**: "pending" (default when created)
- **Transition**: "pending" → "completed" (when marked as complete)
- **Transition**: "completed" → "pending" (when marked as incomplete)

## Task Storage

### Operations
- **add(task)**: Adds a new task to storage, assigns unique ID
- **get(task_id)**: Retrieves a task by its ID
- **update(task_id, **kwargs)**: Updates specified fields of a task
- **delete(task_id)**: Removes a task by its ID
- **list()**: Returns all tasks
- **toggle_status(task_id)**: Toggles task status between "pending" and "completed"

### Validation Rules for Operations
- **add()**: Validates task data before storing
- **get(), update(), delete(), toggle_status()**: Verify task exists before operation
- **update()**: Only allows updating specific fields (title, description, status)
- **toggle_status()**: Ensures status transition is valid