"""
Command Line Interface for the Todo In-Memory Python Console App.
Handles user interaction and menu display.
"""
from typing import Optional
from services import TaskService


def handle_add_task(service: TaskService) -> None:
    """
    Handle adding a new task via the CLI.

    Args:
        service (TaskService): The task service to use for creating tasks
    """
    print("\n--- Add New Task ---")
    title = input("Enter task title (1-200 characters): ").strip()

    if not title:
        print("Error: Task title cannot be empty.")
        return

    if len(title) > 200:
        print(f"Error: Task title exceeds 200 characters ({len(title)} entered).")
        return

    description = input("Enter task description (optional, max 1000 characters): ").strip()

    if len(description) > 1000:
        print(f"Error: Task description exceeds 1000 characters ({len(description)} entered).")
        return

    task = service.create_task(title, description)

    if task:
        print(f"Task added successfully with ID: {task.id}")
    else:
        print("Error: Failed to create task. Please check your input.")


def handle_list_tasks(service: TaskService) -> None:
    """
    Handle listing all tasks via the CLI.

    Args:
        service (TaskService): The task service to use for retrieving tasks
    """
    print("\n--- Task List ---")
    tasks = service.list_tasks()

    if not tasks:
        print("No tasks found.")
        return

    # Print header
    print(f"{'ID':<3} | {'Title':<50} | {'Status':<6} | {'Description':<30}")
    print("-" * 95)

    # Print each task
    for task in tasks:
        status = "Done" if task.completed else "Pending"
        print(f"{task.id:<3} | {task.title[:50]:<50.50} | {status:<6} | {task.description[:30]:<30.30}")


def handle_update_task(service: TaskService) -> None:
    """
    Handle updating a task via the CLI.

    Args:
        service (TaskService): The task service to use for updating tasks
    """
    print("\n--- Update Task ---")

    try:
        task_id = int(input("Enter task ID to update: "))
    except ValueError:
        print("Error: Invalid task ID. Please enter a number.")
        return

    # Check if task exists
    existing_task = service.repository.get_task_by_id(task_id)
    if not existing_task:
        print(f"Error: Task with ID {task_id} not found.")
        return

    print(f"Current task: {existing_task}")

    new_title = input(f"Enter new title (leave blank to keep '{existing_task.title}'): ").strip()
    new_description = input(f"Enter new description (leave blank to keep '{existing_task.description}'): ").strip()

    # Use existing values if user didn't provide new ones
    title_to_use = new_title if new_title else None
    description_to_use = new_description if new_description else None

    # If user wants to keep the same values, we still need to validate lengths
    if title_to_use is None:
        title_to_use = existing_task.title
        if len(title_to_use) > 200:
            print(f"Error: Current title exceeds 200 characters ({len(title_to_use)}).")
            return
    elif title_to_use and len(title_to_use) > 200:
        print(f"Error: New title exceeds 200 characters ({len(title_to_use)}).")
        return

    if description_to_use is None:
        description_to_use = existing_task.description
        if len(description_to_use) > 1000:
            print(f"Error: Current description exceeds 1000 characters ({len(description_to_use)}).")
            return
    elif description_to_use and len(description_to_use) > 1000:
        print(f"Error: New description exceeds 1000 characters ({len(description_to_use)}).")
        return

    success = service.update_task(task_id, title_to_use, description_to_use)

    if success:
        print("Task updated successfully.")
    else:
        print("Error: Failed to update task.")


def handle_delete_task(service: TaskService) -> None:
    """
    Handle deleting a task via the CLI.

    Args:
        service (TaskService): The task service to use for deleting tasks
    """
    print("\n--- Delete Task ---")

    try:
        task_id = int(input("Enter task ID to delete: "))
    except ValueError:
        print("Error: Invalid task ID. Please enter a number.")
        return

    success = service.delete_task(task_id)

    if success:
        print(f"Task with ID {task_id} deleted successfully.")
    else:
        print(f"Error: Task with ID {task_id} not found.")


def handle_toggle_task(service: TaskService) -> None:
    """
    Handle toggling a task's completion status via the CLI.

    Args:
        service (TaskService): The task service to use for toggling task status
    """
    print("\n--- Toggle Task Status ---")

    try:
        task_id = int(input("Enter task ID to toggle: "))
    except ValueError:
        print("Error: Invalid task ID. Please enter a number.")
        return

    success = service.toggle_task_status(task_id)

    if success:
        task = service.repository.get_task_by_id(task_id)
        status = "completed" if task.completed else "incomplete"
        print(f"Task with ID {task_id} marked as {status}.")
    else:
        print(f"Error: Task with ID {task_id} not found.")


def show_menu() -> None:
    """Display the main menu options."""
    print("\n" + "="*50)
    print("Todo In-Memory Python Console App")
    print("="*50)
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Toggle Task Completion")
    print("6. Search Tasks")
    print("7. Sort Tasks")
    print("8. Exit")
    print("="*50)


def handle_search_tasks(service: TaskService) -> None:
    """
    Handle searching for tasks via the CLI.

    Args:
        service (TaskService): The task service to use for searching tasks
    """
    print("\n--- Search Tasks ---")
    query = input("Enter search query: ").strip()

    if not query:
        print("Error: Search query cannot be empty.")
        return

    results = service.search_tasks(query)

    if not results:
        print("No tasks found matching your query.")
        return

    # Print header
    print(f"\nSearch results for '{query}':")
    print(f"{'ID':<3} | {'Title':<50} | {'Status':<6} | {'Description':<30}")
    print("-" * 95)

    # Print each task
    for task in results:
        status = "Done" if task.completed else "Pending"
        print(f"{task.id:<3} | {task.title[:50]:<50.50} | {status:<6} | {task.description[:30]:<30.30}")


def handle_sort_tasks(service: TaskService) -> None:
    """
    Handle sorting tasks via the CLI.

    Args:
        service (TaskService): The task service to use for sorting tasks
    """
    print("\n--- Sort Tasks ---")
    print("Sort by:")
    print("1. ID")
    print("2. Title")
    print("3. Status")

    try:
        sort_choice = input("Select sort option (1-3): ").strip()
    except ValueError:
        print("Error: Invalid sort option. Please enter a number.")
        return

    if sort_choice == "1":
        sort_key = "id"
    elif sort_choice == "2":
        sort_key = "title"
    elif sort_choice == "3":
        sort_key = "completed"
    else:
        print("Error: Invalid sort option. Please select 1, 2, or 3.")
        return

    order_choice = input("Sort in descending order? (y/n): ").strip().lower()
    reverse = order_choice.startswith('y')

    sorted_tasks = service.sort_tasks(sort_key, reverse)

    if not sorted_tasks:
        print("No tasks to display.")
        return

    # Print header
    print(f"\nTasks sorted by {sort_key} ({'descending' if reverse else 'ascending'}):")
    print(f"{'ID':<3} | {'Title':<50} | {'Status':<6} | {'Description':<30}")
    print("-" * 95)

    # Print each task
    for task in sorted_tasks:
        status = "Done" if task.completed else "Pending"
        print(f"{task.id:<3} | {task.title[:50]:<50.50} | {status:<6} | {task.description[:30]:<30.30}")


def run_cli_loop(service: TaskService) -> None:
    """
    Run the main CLI loop.

    Args:
        service (TaskService): The task service to use for operations
    """
    while True:
        show_menu()

        try:
            choice = input("Select an option (1-8): ").strip()
        except KeyboardInterrupt:
            print("\n\nExiting application...")
            break

        if choice == "1":
            handle_add_task(service)
        elif choice == "2":
            handle_list_tasks(service)
        elif choice == "3":
            handle_update_task(service)
        elif choice == "4":
            handle_delete_task(service)
        elif choice == "5":
            handle_toggle_task(service)
        elif choice == "6":
            handle_search_tasks(service)
        elif choice == "7":
            handle_sort_tasks(service)
        elif choice == "8":
            print("Thank you for using the Todo App. Goodbye!")
            break
        else:
            print("Invalid option. Please select a number between 1 and 8.")