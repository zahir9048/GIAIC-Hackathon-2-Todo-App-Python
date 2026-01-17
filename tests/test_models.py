"""
Unit tests for the Task model in the CLI Todo application.
"""
import pytest
from datetime import datetime
from src.models import Task


def test_task_creation_with_required_fields():
    """Test creating a task with only required fields."""
    task = Task(id=1, title="Test Task")

    assert task.id == 1
    assert task.title == "Test Task"
    assert task.status == "pending"
    assert task.description is None
    assert isinstance(task.created_at, datetime)


def test_task_creation_with_all_fields():
    """Test creating a task with all fields."""
    now = datetime.now()
    task = Task(id=1, title="Test Task", description="Test Description", status="completed", created_at=now)

    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.status == "completed"
    assert task.created_at == now


def test_task_title_validation_min_length():
    """Test that task title must be at least 1 character."""
    with pytest.raises(ValueError, match="Title cannot be empty or whitespace-only"):
        Task(id=1, title="")


def test_task_title_validation_max_length():
    """Test that task title must be no more than 200 characters."""
    long_title = "t" * 201
    with pytest.raises(ValueError, match="Title must be between 1 and 200 characters"):
        Task(id=1, title=long_title)


def test_task_title_whitespace_only():
    """Test that task title cannot be whitespace-only."""
    with pytest.raises(ValueError, match="Title cannot be empty or whitespace-only"):
        Task(id=1, title="   ")


def test_task_description_max_length():
    """Test that task description cannot exceed 1000 characters."""
    long_description = "d" * 1001
    with pytest.raises(ValueError, match="Description must be 1000 characters or less"):
        Task(id=1, title="Test Task", description=long_description)


def test_task_status_validation():
    """Test that task status must be either 'pending' or 'completed'."""
    with pytest.raises(ValueError, match="Status must be either 'pending' or 'completed'"):
        Task(id=1, title="Test Task", status="invalid")


def test_task_str_representation():
    """Test the string representation of a task."""
    task = Task(id=1, title="Test Task", status="pending")
    expected_pending = "○ [1] Test Task - PENDING"
    assert str(task) == expected_pending

    task_completed = Task(id=1, title="Test Task", status="completed")
    expected_completed = "✓ [1] Test Task - COMPLETED"
    assert str(task_completed) == expected_completed


def test_task_toggle_status():
    """Test toggling task status."""
    task_pending = Task(id=1, title="Test Task", status="pending")
    task_toggled = task_pending.toggle_status()

    assert task_toggled.status == "completed"
    assert task_toggled.id == task_pending.id
    assert task_toggled.title == task_pending.title


def test_task_validation_for_title_only():
    """Test adding tasks with title only (for US1 acceptance criteria)."""
    task = Task(id=1, title="Simple Task")

    assert task.id == 1
    assert task.title == "Simple Task"
    assert task.status == "pending"
    assert task.description is None


def test_task_validation_for_title_and_description():
    """Test adding tasks with title and description (for US1 acceptance criteria)."""
    long_description = "d" * 1000  # Maximum allowed description length
    task = Task(id=1, title="Task with Description", description=long_description)

    assert task.id == 1
    assert task.title == "Task with Description"
    assert task.description == long_description
    assert task.status == "pending"