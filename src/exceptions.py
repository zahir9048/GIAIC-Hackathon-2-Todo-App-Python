"""
Custom exceptions for task operations in the CLI Todo application.
"""

class TaskNotFoundError(Exception):
    """Raised when a task with the specified ID is not found."""
    def __init__(self, task_id: int):
        self.task_id = task_id
        super().__init__(f"Task with ID {task_id} not found")


class InvalidTaskError(Exception):
    """Raised when a task validation fails."""
    def __init__(self, message: str):
        super().__init__(message)


class DuplicateTaskError(Exception):
    """Raised when trying to add a duplicate task."""
    def __init__(self, task_id: int):
        self.task_id = task_id
        super().__init__(f"Task with ID {task_id} already exists")