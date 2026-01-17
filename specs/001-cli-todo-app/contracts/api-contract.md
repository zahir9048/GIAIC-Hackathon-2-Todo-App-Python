# CLI Todo Application API Contract

## Task Management Operations

### Add Task
- **Operation**: Create a new task
- **Input**: title (string, required, 1-200 chars), description (string, optional, max 1000 chars)
- **Output**: Task object with assigned ID and "pending" status
- **Validation**: Title must be 1-200 characters, description max 1000 characters
- **Error Conditions**: Invalid input format, missing required fields

### List Tasks
- **Operation**: Retrieve all tasks
- **Input**: None
- **Output**: Array of Task objects with ID, title, description, and status
- **Special Case**: Return appropriate message if no tasks exist

### Get Task
- **Operation**: Retrieve a specific task by ID
- **Input**: task_id (integer)
- **Output**: Task object or error if not found
- **Error Conditions**: Task ID does not exist

### Update Task
- **Operation**: Modify an existing task
- **Input**: task_id (integer), title (optional), description (optional)
- **Output**: Updated Task object
- **Validation**: Task must exist, title if provided must be 1-200 characters
- **Error Conditions**: Task ID does not exist, invalid input format

### Delete Task
- **Operation**: Remove a task by ID
- **Input**: task_id (integer)
- **Output**: Success confirmation or error
- **Validation**: Task must exist, user confirmation required
- **Error Conditions**: Task ID does not exist, user cancels operation

### Toggle Task Status
- **Operation**: Switch task status between "pending" and "completed"
- **Input**: task_id (integer)
- **Output**: Updated Task object with new status
- **Validation**: Task must exist
- **Error Conditions**: Task ID does not exist