"""
Unit tests for the CLI interface in the CLI Todo application.
"""
import io
import sys
from unittest.mock import Mock, patch
import pytest
from src.cli import TodoCLI
from src.storage import TaskStorage
from src.exceptions import TaskNotFoundError


def test_initialization():
    """Test that TodoCLI initializes with a TaskStorage instance."""
    cli = TodoCLI()

    assert isinstance(cli.storage, TaskStorage)


def test_display_menu():
    """Test that the menu displays correctly."""
    cli = TodoCLI()

    # Capture the output of display_menu
    captured_output = io.StringIO()
    with patch('sys.stdout', captured_output):
        cli.display_menu()

    output = captured_output.getvalue()
    assert "1. Add Task" in output
    assert "2. View All Tasks" in output
    assert "3. Update Task" in output
    assert "4. Delete Task" in output
    assert "5. Toggle Task Status" in output
    assert "6. Exit" in output


def test_add_task_interactive_title_only():
    """Test adding a task with title only through the CLI interface (US1 acceptance criteria)."""
    cli = TodoCLI()

    # Mock user input for title and empty description (to skip)
    with patch('builtins.input', side_effect=["Test Task Title", ""]):
        task = cli.add_task_interactive()

    assert task.title == "Test Task Title"
    assert task.status == "pending"
    assert task.description is None


def test_add_task_interactive_with_description():
    """Test adding a task with title and description through the CLI interface (US1 acceptance criteria)."""
    cli = TodoCLI()

    # Mock user input for title and description
    with patch('builtins.input', side_effect=["Test Task Title", "Test Description"]):
        task = cli.add_task_interactive()

    assert task.title == "Test Task Title"
    assert task.description == "Test Description"
    assert task.status == "pending"


def test_add_task_interactive_max_description_length():
    """Test adding a task with maximum allowed description length (US1 acceptance criteria)."""
    cli = TodoCLI()
    max_description = "d" * 1000  # Maximum allowed description length

    # Mock user input for title and max description
    with patch('builtins.input', side_effect=["Test Task Title", max_description]):
        task = cli.add_task_interactive()

    assert task.title == "Test Task Title"
    assert task.description == max_description
    assert task.status == "pending"


def test_view_all_tasks_empty():
    """Test viewing all tasks when the list is empty."""
    cli = TodoCLI()

    # Capture the output
    captured_output = io.StringIO()
    with patch('sys.stdout', captured_output):
        cli.view_all_tasks()

    output = captured_output.getvalue()
    assert "No tasks found." in output


def test_view_all_tasks_with_tasks():
    """Test viewing all tasks when there are tasks in the storage (US2 acceptance criteria)."""
    cli = TodoCLI()

    # Add multiple tasks
    cli.storage.add("Test Task 1", "Test Description 1")
    cli.storage.add("Test Task 2", "Test Description 2", status="completed")
    cli.storage.add("Test Task 3", status="pending")

    # Capture the output
    captured_output = io.StringIO()
    with patch('sys.stdout', captured_output):
        cli.view_all_tasks()

    output = captured_output.getvalue()
    assert "Test Task 1" in output
    assert "Test Description 1" in output
    assert "Test Task 2" in output
    assert "Test Description 2" in output
    assert "Test Task 3" in output
    assert "3 total" in output  # Check that the total count is displayed


def test_view_all_tasks_readable_format():
    """Test that tasks are displayed in a readable format with ID, title, and status (US2 acceptance criteria)."""
    cli = TodoCLI()

    # Add a task
    task = cli.storage.add("Readable Task", status="pending")

    # Capture the output
    captured_output = io.StringIO()
    with patch('sys.stdout', captured_output):
        cli.view_all_tasks()

    output = captured_output.getvalue()
    # Check for readable format elements
    assert f"[{task.id}]" in output  # ID should be shown
    assert "Readable Task" in output  # Title should be shown
    assert "PENDING" in output  # Status should be shown in uppercase
    assert "○" in output  # Pending symbol should be shown


def test_get_task_id_input():
    """Test getting task ID from user input."""
    cli = TodoCLI()

    with patch('builtins.input', return_value="5"):
        task_id = cli.get_task_id_input()

    assert task_id == 5


def test_get_task_id_input_invalid():
    """Test handling invalid task ID input."""
    cli = TodoCLI()

    with patch('builtins.input', side_effect=["invalid", "5"]):
        task_id = cli.get_task_id_input()

    assert task_id == 5


def test_update_task_interactive():
    """Test updating a task through the CLI interface."""
    cli = TodoCLI()

    # Add a task first
    task = cli.storage.add("Original Title", "Original Description")

    # Mock user inputs: task ID, new title, new description
    with patch('builtins.input', side_effect=[str(task.id), "Updated Title", "Updated Description"]):
        result = cli.update_task_interactive()

    # Verify the task was updated
    updated_task = cli.storage.get(task.id)
    assert updated_task.title == "Updated Title"
    assert updated_task.description == "Updated Description"


def test_update_task_interactive_title_only():
    """Test updating task title only (US4 acceptance criteria)."""
    cli = TodoCLI()

    # Add a task first
    task = cli.storage.add("Original Title", "Original Description")

    # Mock user inputs: task ID, new title, empty string to keep current description
    with patch('builtins.input', side_effect=[str(task.id), "Updated Title", ""]):
        result = cli.update_task_interactive()

    # Verify the task was updated
    updated_task = cli.storage.get(task.id)
    assert updated_task.title == "Updated Title"
    assert updated_task.description == "Original Description"  # Should remain unchanged


def test_update_task_interactive_description_only():
    """Test updating task description only (US4 acceptance criteria)."""
    cli = TodoCLI()

    # Add a task first
    task = cli.storage.add("Original Title", "Original Description")

    # Mock user inputs: task ID, empty string to keep current title, new description
    with patch('builtins.input', side_effect=[str(task.id), "", "Updated Description"]):
        result = cli.update_task_interactive()

    # Verify the task was updated
    updated_task = cli.storage.get(task.id)
    assert updated_task.title == "Original Title"  # Should remain unchanged
    assert updated_task.description == "Updated Description"


def test_update_task_validate_task_exists():
    """Test that updating validates task exists before allowing updates (US4 acceptance criteria)."""
    cli = TodoCLI()

    # Mock user inputs: non-existent task ID
    with patch('builtins.input', side_effect=["999", "Updated Title", "Updated Description"]):
        result = cli.update_task_interactive()

    # Result should be None since task doesn't exist
    assert result is None


def test_update_task_handles_invalid_id():
    """Test handling invalid task IDs during update (US4 acceptance criteria)."""
    cli = TodoCLI()

    # Add a task first
    task = cli.storage.add("Original Title", "Original Description")

    # Mock user inputs: invalid task ID input (first attempt), then valid task ID (second attempt)
    # This simulates the get_task_id_input method handling invalid input internally
    # For this test, let's test the scenario where the user enters an invalid ID and gets an error
    with patch('builtins.input', side_effect=["999", "Updated Title", "Updated Description"]):
        result = cli.update_task_interactive()

    # Result should be None since task ID 999 doesn't exist
    assert result is None


def test_delete_task_interactive():
    """Test deleting a task through the CLI interface."""
    cli = TodoCLI()

    # Add a task first
    task = cli.storage.add("Test Task")

    # Mock user inputs: task ID, confirmation (yes)
    with patch('builtins.input', side_effect=[str(task.id), "yes"]):
        result = cli.delete_task_interactive()

    # Verify the task was deleted
    assert len(cli.storage.list()) == 0


def test_delete_task_interactive_with_confirmation():
    """Test deleting a task with confirmation (US5 acceptance criteria)."""
    cli = TodoCLI()

    # Add a task first
    task = cli.storage.add("Test Task")

    # Mock user inputs: task ID, confirmation (yes)
    with patch('builtins.input', side_effect=[str(task.id), "yes"]):
        result = cli.delete_task_interactive()

    # Verify the task was deleted
    assert len(cli.storage.list()) == 0


def test_delete_task_interactive_cancel():
    """Test canceling task deletion through the CLI interface."""
    cli = TodoCLI()

    # Add a task first
    task = cli.storage.add("Test Task")

    # Mock user inputs: task ID, confirmation (no)
    with patch('builtins.input', side_effect=[str(task.id), "no"]):
        result = cli.delete_task_interactive()

    # Verify the task was not deleted
    assert len(cli.storage.list()) == 1


def test_delete_task_interactive_confirm_with_various_responses():
    """Test deleting a task with various confirmation responses (US5 acceptance criteria)."""
    cli = TodoCLI()

    # Test with 'y' response
    task1 = cli.storage.add("Test Task 1")
    with patch('builtins.input', side_effect=[str(task1.id), "y"]):
        result1 = cli.delete_task_interactive()
    assert len(cli.storage.list()) == 0

    # Add another task for next test
    task2 = cli.storage.add("Test Task 2")
    with patch('builtins.input', side_effect=[str(task2.id), "Y"]):
        result2 = cli.delete_task_interactive()
    assert len(cli.storage.list()) == 0


def test_delete_task_validate_task_exists():
    """Test that deleting validates task exists before allowing deletion (US5 acceptance criteria)."""
    cli = TodoCLI()

    # Mock user input for non-existent task ID
    with patch('builtins.input', side_effect=["999", "yes"]):
        result = cli.delete_task_interactive()

    # Result should be False since task doesn't exist
    assert result is False


def test_delete_task_permanently_removed():
    """Test that deleted tasks are permanently removed (US5 acceptance criteria)."""
    cli = TodoCLI()

    # Add a task first
    task = cli.storage.add("Test Task")

    # Mock user inputs: task ID, confirmation (yes)
    with patch('builtins.input', side_effect=[str(task.id), "yes"]):
        result = cli.delete_task_interactive()

    # Verify the task is permanently removed
    assert len(cli.storage.list()) == 0
    with pytest.raises(TaskNotFoundError):  # Should raise error when trying to access deleted task
        cli.storage.get(task.id)


def test_toggle_task_status_interactive():
    """Test toggling task status through the CLI interface."""
    cli = TodoCLI()

    # Add a task first
    task = cli.storage.add("Test Task", status="pending")

    # Mock user input for task ID
    with patch('builtins.input', return_value=str(task.id)):
        result = cli.toggle_task_status_interactive()

    # Verify the status was toggled
    updated_task = cli.storage.get(task.id)
    assert updated_task.status == "completed"


def test_toggle_task_status_interactive_from_pending_to_completed():
    """Test toggling task status from pending to completed (US3 acceptance criteria)."""
    cli = TodoCLI()

    # Add a task with pending status
    task = cli.storage.add("Test Task", status="pending")

    # Mock user input for task ID
    with patch('builtins.input', return_value=str(task.id)):
        result = cli.toggle_task_status_interactive()

    # Verify the status was toggled to completed
    updated_task = cli.storage.get(task.id)
    assert updated_task.status == "completed"


def test_toggle_task_status_interactive_from_completed_to_pending():
    """Test toggling task status from completed to pending (US3 acceptance criteria)."""
    cli = TodoCLI()

    # Add a task with completed status
    task = cli.storage.add("Test Task", status="completed")

    # Mock user input for task ID
    with patch('builtins.input', return_value=str(task.id)):
        result = cli.toggle_task_status_interactive()

    # Verify the status was toggled to pending
    updated_task = cli.storage.get(task.id)
    assert updated_task.status == "pending"


def test_toggle_task_status_validate_task_exists():
    """Test that toggling status validates task exists before operation (US3 acceptance criteria)."""
    cli = TodoCLI()

    # Mock user input for non-existent task ID
    with patch('builtins.input', return_value="999"):
        result = cli.toggle_task_status_interactive()

    # Result should be None since task doesn't exist
    assert result is None


def test_run_exit():
    """Test exiting the CLI application."""
    cli = TodoCLI()

    # Mock user input to exit
    with patch('builtins.input', return_value="6"):
        # Should raise SystemExit when user chooses to exit
        with pytest.raises(SystemExit):
            cli.run()


def test_run_invalid_choice():
    """Test handling invalid menu choice."""
    cli = TodoCLI()

    # Mock user input for an invalid choice, then exit
    with patch('builtins.input', side_effect=["99", "6"]):
        with pytest.raises(SystemExit):
            cli.run()


def test_input_validation_at_cli_level():
    """Test input validation at CLI level for all operations (validation requirement)."""
    cli = TodoCLI()

    # Test adding a task with invalid title (empty)
    with patch('builtins.input', side_effect=["", "Valid Description"]):
        result = cli.add_task_interactive()
        assert result is None  # Should return None due to validation error

    # Test adding a task with too long title
    long_title = "t" * 201
    with patch('builtins.input', side_effect=[long_title, "Valid Description"]):
        result = cli.add_task_interactive()
        assert result is None  # Should return None due to validation error

    # Test adding a task with too long description
    long_description = "d" * 1001
    with patch('builtins.input', side_effect=["Valid Title", long_description]):
        result = cli.add_task_interactive()
        assert result is None  # Should return None due to validation error


def test_handle_invalid_task_ids_gracefully_in_cli():
    """Test handling invalid task IDs gracefully in CLI with proper error messages (validation requirement)."""
    cli = TodoCLI()

    # Test getting invalid task ID in update
    with patch('builtins.input', side_effect=["999", "New Title", "New Description"]):
        result = cli.update_task_interactive()
        assert result is None  # Should return None for non-existent task

    # Test getting invalid task ID in delete
    with patch('builtins.input', side_effect=["999", "yes"]):
        result = cli.delete_task_interactive()
        assert result is False  # Should return False for non-existent task

    # Test getting invalid task ID in toggle status
    with patch('builtins.input', return_value="999"):
        result = cli.toggle_task_status_interactive()
        assert result is None  # Should return None for non-existent task


def test_provide_clear_error_messages():
    """Test that clear error messages are provided when validation fails (validation requirement)."""
    cli = TodoCLI()

    # Capture stdout to verify error messages
    captured_output = io.StringIO()
    with patch('sys.stdout', captured_output):
        with patch('builtins.input', side_effect=["", "Valid Description"]):
            result = cli.add_task_interactive()

    output = captured_output.getvalue()
    # Should contain error message about invalid input
    assert "Error adding task:" in output


def test_never_crash_on_bad_input():
    """Test that the application never crashes on bad input (validation requirement)."""
    cli = TodoCLI()

    # Try various bad inputs to make sure the app doesn't crash
    try:
        # Invalid title
        with patch('builtins.input', side_effect=["", "Valid Description"]):
            cli.add_task_interactive()

        # Invalid task ID
        with patch('builtins.input', side_effect=["999", "New Title", "New Description"]):
            cli.update_task_interactive()

        # Invalid task ID for deletion
        with patch('builtins.input', side_effect=["999", "yes"]):
            cli.delete_task_interactive()

        # Invalid task ID for toggle
        with patch('builtins.input', return_value="999"):
            cli.toggle_task_status_interactive()

        # All operations should complete without crashing
        assert True
    except Exception as e:
        pytest.fail(f"Application crashed with bad input: {e}")