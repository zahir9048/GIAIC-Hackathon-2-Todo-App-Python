"""
In-memory storage manager for the CLI Todo application.
"""
from typing import Dict, List, Optional
from .models import Task
from .exceptions import TaskNotFoundError


class TaskStorage:
    """
    Manages a collection of tasks in memory.

    Handles all CRUD operations for tasks with validation and error handling.
    """

    def __init__(self):
        """Initialize the storage with an empty task collection and ID counter."""
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add(self, title: str, description: Optional[str] = None, status: str = "pending") -> Task:
        """
        Add a new task to storage with validation and auto-ID assignment.

        Args:
            title (str): Task title (required, 1-200 characters)
            description (str, optional): Task description (max 1000 characters)
            status (str, optional): Task status, either 'pending' or 'completed' (default: 'pending')

        Returns:
            Task: The created Task object with assigned ID and status

        Raises:
            InvalidTaskError: If the task data is invalid
        """
        # Validate inputs before creating the task
        if not isinstance(title, str) or len(title.strip()) == 0:
            raise ValueError("Title must be a non-empty string")

        if len(title) < 1 or len(title) > 200:
            raise ValueError("Title must be between 1 and 200 characters")

        if description is not None and isinstance(description, str) and len(description) > 1000:
            raise ValueError("Description must be 1000 characters or less")

        if status not in ["pending", "completed"]:
            raise ValueError("Status must be either 'pending' or 'completed'")

        # Create task with auto-assigned ID and provided status
        task = Task(id=self._next_id, title=title, description=description, status=status)

        # Store the task and increment ID counter
        self._tasks[self._next_id] = task
        self._next_id += 1

        return task

    def get(self, task_id: int) -> Task:
        """
        Retrieve a task by its ID.

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Task: The requested Task object

        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        if task_id not in self._tasks:
            raise TaskNotFoundError(task_id)
        return self._tasks[task_id]

    def update(self, task_id: int, **kwargs) -> Task:
        """
        Update specified fields of a task.

        Args:
            task_id (int): The ID of the task to update
            **kwargs: Fields to update (title, description, status)

        Returns:
            Task: The updated Task object

        Raises:
            TaskNotFoundError: If no task with the given ID exists
            ValueError: If invalid fields are provided or validation fails
        """
        if task_id not in self._tasks:
            raise TaskNotFoundError(task_id)

        # Get the current task
        current_task = self._tasks[task_id]

        # Prepare updated field values
        updated_fields = {
            'id': current_task.id,
            'title': kwargs.get('title', current_task.title),
            'description': kwargs.get('description', current_task.description),
            'status': kwargs.get('status', current_task.status),
            'created_at': current_task.created_at
        }

        # Validate the updated task
        updated_task = Task(**updated_fields)

        # Update the task in storage
        self._tasks[task_id] = updated_task
        return updated_task

    def delete(self, task_id: int) -> bool:
        """
        Remove a task by its ID.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was successfully deleted, False otherwise

        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        if task_id not in self._tasks:
            raise TaskNotFoundError(task_id)

        del self._tasks[task_id]
        return True

    def list(self) -> List[Task]:
        """
        Retrieve all tasks.

        Returns:
            List[Task]: A list of all Task objects in the storage
        """
        return list(self._tasks.values())

    def toggle_status(self, task_id: int) -> Task:
        """
        Toggle the status of a task between pending and completed.

        Args:
            task_id (int): The ID of the task to toggle

        Returns:
            Task: The updated Task object with toggled status

        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        if task_id not in self._tasks:
            raise TaskNotFoundError(task_id)

        # Get the current task and toggle its status
        current_task = self._tasks[task_id]
        toggled_task = current_task.toggle_status()

        # Update the task in storage
        self._tasks[task_id] = toggled_task
        return toggled_task

    @property
    def next_id(self) -> int:
        """
        Get the next available task ID.

        Returns:
            int: The next ID that will be assigned to a new task
        """
        return self._next_id