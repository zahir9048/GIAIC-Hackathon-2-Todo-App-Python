"""
Task data model for the CLI Todo application.
"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """
    Represents a todo item with id, title, description, status, and creation timestamp.

    Attributes:
        id (int): Unique identifier for the task
        title (str): Task title (required, 1-200 characters)
        description (str): Optional task description (max 1000 characters)
        status (str): Task status, either 'pending' or 'completed'
        created_at (datetime): Timestamp of when the task was created
    """
    id: int
    title: str
    description: Optional[str] = None
    status: str = "pending"
    created_at: datetime = None

    def __post_init__(self):
        """Initialize the created_at field if not provided."""
        if self.created_at is None:
            self.created_at = datetime.now()

        # Validate the task data
        self._validate()

    def _validate(self):
        """Validate task attributes according to requirements."""
        # Validate title
        if not isinstance(self.title, str):
            raise ValueError("Title must be a string")
        if len(self.title.strip()) == 0:
            raise ValueError("Title cannot be empty or whitespace-only")
        if len(self.title) < 1 or len(self.title) > 200:
            raise ValueError("Title must be between 1 and 200 characters")

        # Validate description if provided
        if self.description is not None and isinstance(self.description, str):
            if len(self.description) > 1000:
                raise ValueError("Description must be 1000 characters or less")

        # Validate status
        if self.status not in ["pending", "completed"]:
            raise ValueError("Status must be either 'pending' or 'completed'")

    def __str__(self) -> str:
        """
        String representation of the task for display purposes.

        Returns:
            str: Formatted string representation of the task
        """
        status_symbol = "✓" if self.status == "completed" else "○"
        return f"{status_symbol} [{self.id}] {self.title} - {self.status.upper()}"

    def toggle_status(self) -> 'Task':
        """
        Toggle the task status between pending and completed.

        Returns:
            Task: A new Task instance with the toggled status
        """
        new_status = "completed" if self.status == "pending" else "pending"
        return Task(
            id=self.id,
            title=self.title,
            description=self.description,
            status=new_status,
            created_at=self.created_at
        )