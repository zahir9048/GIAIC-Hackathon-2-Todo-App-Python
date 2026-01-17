"""
Unit tests for the TaskStorage class in the CLI Todo application.
"""
import pytest
from src.storage import TaskStorage
from src.models import Task
from src.exceptions import TaskNotFoundError


def test_initial_state():
    """Test that storage starts with no tasks and ID counter at 1."""
    storage = TaskStorage()

    assert len(storage.list()) == 0
    assert storage.next_id == 1


def test_add_task_basic():
    """Test adding a task with title only (US1 acceptance criteria)."""
    storage = TaskStorage()
    task = storage.add("Test Task")

    assert task.id == 1
    assert task.title == "Test Task"
    assert task.status == "pending"
    assert len(storage.list()) == 1


def test_add_task_with_description():
    """Test adding a task with title and description (US1 acceptance criteria)."""
    storage = TaskStorage()
    task = storage.add("Test Task", "Test Description")

    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.status == "pending"
    assert len(storage.list()) == 1


def test_add_task_with_max_description_length():
    """Test adding a task with maximum allowed description length (US1 acceptance criteria)."""
    storage = TaskStorage()
    max_description = "d" * 1000  # Maximum allowed description length
    task = storage.add("Test Task", max_description)

    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == max_description
    assert task.status == "pending"


def test_add_task_auto_assigns_unique_ids():
    """Test that adding multiple tasks assigns unique IDs."""
    storage = TaskStorage()

    task1 = storage.add("Task 1")
    task2 = storage.add("Task 2")
    task3 = storage.add("Task 3")

    assert task1.id == 1
    assert task2.id == 2
    assert task3.id == 3
    assert len(storage.list()) == 3


def test_get_existing_task():
    """Test retrieving an existing task."""
    storage = TaskStorage()
    added_task = storage.add("Test Task")

    retrieved_task = storage.get(1)

    assert retrieved_task.id == added_task.id
    assert retrieved_task.title == added_task.title


def test_get_nonexistent_task():
    """Test retrieving a non-existent task raises TaskNotFoundError."""
    storage = TaskStorage()

    with pytest.raises(TaskNotFoundError):
        storage.get(999)


def test_update_task_title():
    """Test updating a task's title."""
    storage = TaskStorage()
    original_task = storage.add("Original Title")

    updated_task = storage.update(1, title="Updated Title")

    assert updated_task.id == 1
    assert updated_task.title == "Updated Title"
    assert updated_task.status == "pending"  # Status should remain unchanged


def test_update_task_description():
    """Test updating a task's description."""
    storage = TaskStorage()
    original_task = storage.add("Test Task", "Original Description")

    updated_task = storage.update(1, description="Updated Description")

    assert updated_task.id == 1
    assert updated_task.title == "Test Task"  # Title should remain unchanged
    assert updated_task.description == "Updated Description"


def test_update_task_status():
    """Test updating a task's status."""
    storage = TaskStorage()
    original_task = storage.add("Test Task")

    updated_task = storage.update(1, status="completed")

    assert updated_task.id == 1
    assert updated_task.title == "Test Task"  # Title should remain unchanged
    assert updated_task.status == "completed"


def test_update_nonexistent_task():
    """Test updating a non-existent task raises TaskNotFoundError."""
    storage = TaskStorage()

    with pytest.raises(TaskNotFoundError):
        storage.update(999, title="New Title")


def test_delete_task():
    """Test deleting an existing task."""
    storage = TaskStorage()
    storage.add("Test Task")

    result = storage.delete(1)

    assert result is True
    assert len(storage.list()) == 0

    # Verify the task is really gone
    with pytest.raises(TaskNotFoundError):
        storage.get(1)


def test_delete_nonexistent_task():
    """Test deleting a non-existent task raises TaskNotFoundError."""
    storage = TaskStorage()

    with pytest.raises(TaskNotFoundError):
        storage.delete(999)


def test_list_tasks_empty():
    """Test listing tasks when storage is empty."""
    storage = TaskStorage()

    tasks = storage.list()

    assert len(tasks) == 0


def test_list_tasks_multiple():
    """Test listing multiple tasks."""
    storage = TaskStorage()
    task1 = storage.add("Task 1")
    task2 = storage.add("Task 2", "Description for Task 2")
    task3 = storage.add("Task 3", status="completed")

    tasks = storage.list()

    assert len(tasks) == 3
    assert task1 in tasks
    assert task2 in tasks
    assert task3 in tasks


def test_toggle_status():
    """Test toggling a task's status."""
    storage = TaskStorage()
    task = storage.add("Test Task", status="pending")

    # Toggle from pending to completed
    toggled_task = storage.toggle_status(1)

    assert toggled_task.status == "completed"

    # Toggle back to pending
    toggled_back_task = storage.toggle_status(1)

    assert toggled_back_task.status == "pending"


def test_toggle_nonexistent_task():
    """Test toggling status of a non-existent task raises TaskNotFoundError."""
    storage = TaskStorage()

    with pytest.raises(TaskNotFoundError):
        storage.toggle_status(999)


def test_list_all_tasks():
    """Test listing all tasks (US2 acceptance criteria)."""
    storage = TaskStorage()

    # Add multiple tasks
    task1 = storage.add("Task 1", "Description 1")
    task2 = storage.add("Task 2", "Description 2", status="completed")
    task3 = storage.add("Task 3")

    tasks = storage.list()

    assert len(tasks) == 3
    assert task1 in tasks
    assert task2 in tasks
    assert task3 in tasks

    # Verify each task has the correct attributes
    for task in tasks:
        assert hasattr(task, 'id')
        assert hasattr(task, 'title')
        assert hasattr(task, 'status')
        assert task.status in ["pending", "completed"]


def test_list_empty_tasks():
    """Test listing when no tasks exist (US2 acceptance criteria)."""
    storage = TaskStorage()

    tasks = storage.list()

    assert len(tasks) == 0


def test_toggle_task_status_from_pending_to_completed():
    """Test toggling task status from pending to completed (US3 acceptance criteria)."""
    storage = TaskStorage()
    task = storage.add("Test Task", status="pending")

    toggled_task = storage.toggle_status(task.id)

    assert toggled_task.status == "completed"


def test_toggle_task_status_from_completed_to_pending():
    """Test toggling task status from completed to pending (US3 acceptance criteria)."""
    storage = TaskStorage()
    task = storage.add("Test Task", status="completed")

    toggled_task = storage.toggle_status(task.id)

    assert toggled_task.status == "pending"


def test_toggle_task_status_immediately_reflected():
    """Test that status change is immediately reflected in the task list (US3 acceptance criteria)."""
    storage = TaskStorage()
    task = storage.add("Test Task", status="pending")

    # Toggle status
    storage.toggle_status(task.id)

    # Check that the task in storage has the updated status
    updated_task = storage.get(task.id)
    assert updated_task.status == "completed"


def test_toggle_nonexistent_task_raises_error():
    """Test that toggling status of nonexistent task raises TaskNotFoundError (US3 acceptance criteria)."""
    storage = TaskStorage()

    with pytest.raises(TaskNotFoundError):
        storage.toggle_status(999)


def test_update_task_title():
    """Test updating task title (US4 acceptance criteria)."""
    storage = TaskStorage()
    original_task = storage.add("Original Title", "Original Description")

    updated_task = storage.update(original_task.id, title="Updated Title")

    assert updated_task.title == "Updated Title"
    assert updated_task.description == "Original Description"  # Should remain unchanged
    assert updated_task.status == "pending"  # Should remain unchanged


def test_update_task_description():
    """Test updating task description (US4 acceptance criteria)."""
    storage = TaskStorage()
    original_task = storage.add("Original Title", "Original Description")

    updated_task = storage.update(original_task.id, description="Updated Description")

    assert updated_task.title == "Original Title"  # Should remain unchanged
    assert updated_task.description == "Updated Description"
    assert updated_task.status == "pending"  # Should remain unchanged


def test_update_task_status():
    """Test updating task status (US4 acceptance criteria)."""
    storage = TaskStorage()
    original_task = storage.add("Original Title", "Original Description", status="pending")

    updated_task = storage.update(original_task.id, status="completed")

    assert updated_task.title == "Original Title"  # Should remain unchanged
    assert updated_task.description == "Original Description"  # Should remain unchanged
    assert updated_task.status == "completed"


def test_update_task_multiple_fields():
    """Test updating multiple fields simultaneously (US4 acceptance criteria)."""
    storage = TaskStorage()
    original_task = storage.add("Original Title", "Original Description", status="pending")

    updated_task = storage.update(
        original_task.id,
        title="New Title",
        description="New Description",
        status="completed"
    )

    assert updated_task.title == "New Title"
    assert updated_task.description == "New Description"
    assert updated_task.status == "completed"


def test_update_nonexistent_task_raises_error():
    """Test that updating nonexistent task raises TaskNotFoundError (US4 acceptance criteria)."""
    storage = TaskStorage()

    with pytest.raises(TaskNotFoundError):
        storage.update(999, title="New Title")


def test_update_task_preserves_other_attributes():
    """Test that updating a task preserves other attributes like ID and creation time (US4 acceptance criteria)."""
    storage = TaskStorage()
    original_task = storage.add("Original Title", "Original Description")

    original_created_at = original_task.created_at
    original_id = original_task.id

    updated_task = storage.update(original_task.id, title="Updated Title")

    assert updated_task.id == original_id  # ID should remain the same
    assert updated_task.created_at == original_created_at  # Creation time should remain the same


def test_delete_task_successfully():
    """Test that deleting a task works and removes it permanently (US5 acceptance criteria)."""
    storage = TaskStorage()
    task = storage.add("Test Task", "Test Description")

    # Verify task exists before deletion
    assert len(storage.list()) == 1
    storage.get(task.id)  # Should not raise an exception

    # Delete the task
    result = storage.delete(task.id)

    # Verify the task was deleted
    assert result is True
    assert len(storage.list()) == 0

    # Verify the task no longer exists
    with pytest.raises(TaskNotFoundError):
        storage.get(task.id)


def test_delete_nonexistent_task_raises_error():
    """Test that deleting a nonexistent task raises TaskNotFoundError (US5 acceptance criteria)."""
    storage = TaskStorage()

    with pytest.raises(TaskNotFoundError):
        storage.delete(999)


def test_deleted_task_permanently_removed():
    """Test that deleted tasks are permanently removed (US5 acceptance criteria)."""
    storage = TaskStorage()
    task = storage.add("Test Task")

    # Delete the task
    storage.delete(task.id)

    # Verify it's gone permanently
    all_tasks = storage.list()
    assert task not in all_tasks

    # Verify we can't get it anymore
    with pytest.raises(TaskNotFoundError):
        storage.get(task.id)


def test_input_validation_at_storage_level_title():
    """Test input validation at storage level for title (validation requirement)."""
    storage = TaskStorage()

    # Test empty title
    with pytest.raises(ValueError):
        storage.add("", "Valid Description")

    # Test too short title
    with pytest.raises(ValueError):
        storage.add("", "Valid Description")

    # Test too long title
    long_title = "t" * 201
    with pytest.raises(ValueError):
        storage.add(long_title, "Valid Description")


def test_input_validation_at_storage_level_description():
    """Test input validation at storage level for description (validation requirement)."""
    storage = TaskStorage()

    # Test too long description
    long_description = "d" * 1001
    with pytest.raises(ValueError):
        storage.add("Valid Title", long_description)


def test_input_validation_at_storage_level_status():
    """Test input validation at storage level for status (validation requirement)."""
    storage = TaskStorage()

    # Test invalid status
    with pytest.raises(ValueError):
        storage.add("Valid Title", "Valid Description", status="invalid_status")


def test_handle_invalid_task_ids_gracefully():
    """Test handling invalid task IDs gracefully with custom exceptions (validation requirement)."""
    storage = TaskStorage()

    # Try to get a non-existent task
    with pytest.raises(TaskNotFoundError):
        storage.get(999)

    # Try to update a non-existent task
    with pytest.raises(TaskNotFoundError):
        storage.update(999, title="New Title")

    # Try to delete a non-existent task
    with pytest.raises(TaskNotFoundError):
        storage.delete(999)

    # Try to toggle status of a non-existent task
    with pytest.raises(TaskNotFoundError):
        storage.toggle_status(999)