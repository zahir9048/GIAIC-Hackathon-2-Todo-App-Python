"""
Command-line interface for the CLI Todo application.
"""
from typing import Optional
from .storage import TaskStorage
from .models import Task
from .exceptions import TaskNotFoundError


class TodoCLI:
    """
    Command-line interface for interacting with the Todo application.
    """

    def __init__(self):
        """Initialize the CLI with a TaskStorage instance."""
        self.storage = TaskStorage()

    def display_menu(self):
        """Display the main menu options to the user."""
        print("\n=== CLI Todo Application ===")
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Toggle Task Status")
        print("6. Exit")
        print("============================")

    def get_user_choice(self) -> str:
        """
        Get the user's menu choice.

        Returns:
            str: The user's menu choice as a string
        """
        return input("Enter your choice (1-6): ").strip()

    def add_task_interactive(self) -> Task:
        """
        Interactive method to add a new task with user input.

        Returns:
            Task: The created task object
        """
        print("\n--- Add New Task ---")
        title = input("Enter task title: ").strip()

        try:
            description_input = input("Enter task description (optional, press Enter to skip): ").strip()
            description = description_input if description_input else None

            task = self.storage.add(title, description)
            print(f"\n✓ Task added successfully with ID {task.id}")
            return task
        except ValueError as e:
            print(f"\n✗ Error adding task: {e}")
            return None

    def view_all_tasks(self):
        """Display all tasks in the storage."""
        tasks = self.storage.list()

        if not tasks:
            print("\nNo tasks found.")
            return

        print(f"\n--- All Tasks ({len(tasks)} total) ---")
        for task in tasks:
            print(f"  {task}")
            if task.description:
                print(f"    Description: {task.description}")

    def get_task_id_input(self) -> int:
        """
        Get a task ID from user input with validation.

        Returns:
            int: The valid task ID entered by the user
        """
        while True:
            try:
                task_id_input = input("Enter task ID: ").strip()
                task_id = int(task_id_input)
                if task_id <= 0:
                    print("Task ID must be a positive integer.")
                    continue
                return task_id
            except ValueError:
                print("Invalid input. Please enter a valid task ID (number).")

    def update_task_interactive(self) -> Optional[Task]:
        """
        Interactive method to update an existing task.

        Returns:
            Task: The updated task object, or None if update failed
        """
        print("\n--- Update Task ---")
        task_id = self.get_task_id_input()

        try:
            # Get current task to show existing values
            current_task = self.storage.get(task_id)
            print(f"Current title: {current_task.title}")
            print(f"Current description: {current_task.description or 'None'}")
            print(f"Current status: {current_task.status}")

            new_title = input(f"Enter new title (press Enter to keep '{current_task.title}'): ").strip()
            new_title = new_title if new_title else current_task.title

            new_description = input(f"Enter new description (press Enter to keep '{current_task.description or 'None'}'): ").strip()
            # If user enters an empty string, treat it as None
            new_description = new_description if new_description != "" else current_task.description

            updated_task = self.storage.update(task_id, title=new_title, description=new_description)
            print(f"\n✓ Task {task_id} updated successfully!")
            return updated_task
        except TaskNotFoundError:
            print(f"\n✗ Task with ID {task_id} not found.")
            return None
        except ValueError as e:
            print(f"\n✗ Error updating task: {e}")
            return None

    def delete_task_interactive(self) -> bool:
        """
        Interactive method to delete a task with confirmation.

        Returns:
            bool: True if task was deleted, False otherwise
        """
        print("\n--- Delete Task ---")
        task_id = self.get_task_id_input()

        try:
            task = self.storage.get(task_id)
            print(f"You are about to delete task: {task}")
            confirmation = input("Are you sure? (yes/no): ").strip().lower()

            if confirmation in ['yes', 'y']:
                self.storage.delete(task_id)
                print(f"\n✓ Task {task_id} deleted successfully!")
                return True
            else:
                print("\nDeletion cancelled.")
                return False
        except TaskNotFoundError:
            print(f"\n✗ Task with ID {task_id} not found.")
            return False

    def toggle_task_status_interactive(self) -> Optional[Task]:
        """
        Interactive method to toggle a task's status.

        Returns:
            Task: The task with toggled status, or None if operation failed
        """
        print("\n--- Toggle Task Status ---")
        task_id = self.get_task_id_input()

        try:
            task = self.storage.toggle_status(task_id)
            status_text = "completed" if task.status == "completed" else "pending"
            print(f"\n✓ Task {task_id} marked as {status_text}!")
            return task
        except TaskNotFoundError:
            print(f"\n✗ Task with ID {task_id} not found.")
            return None

    def run(self):
        """Main application loop to run the CLI interface."""
        print("Welcome to the CLI Todo Application!")

        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == '1':
                self.add_task_interactive()
            elif choice == '2':
                self.view_all_tasks()
            elif choice == '3':
                self.update_task_interactive()
            elif choice == '4':
                self.delete_task_interactive()
            elif choice == '5':
                self.toggle_task_status_interactive()
            elif choice == '6':
                print("\nThank you for using the CLI Todo Application. Goodbye!")
                break
            else:
                print(f"\nInvalid choice: '{choice}'. Please enter a number between 1 and 6.")

        raise SystemExit