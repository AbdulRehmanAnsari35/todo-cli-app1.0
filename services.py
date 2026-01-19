"""
Services for the Todo In-Memory Python Console App.
Contains business logic and validation.
"""
from typing import List, Optional
from models import Task
from repository import InMemoryTaskRepository


class TaskService:
    """
    Service class for managing business logic and validation for tasks.
    """

    def __init__(self, repository: InMemoryTaskRepository):
        """
        Initialize the service with a repository.

        Args:
            repository (InMemoryTaskRepository): The repository to use for data operations
        """
        self.repository = repository

    def create_task(self, title: str, description: str = "") -> Optional[Task]:
        """
        Create a new task with validation.

        Args:
            title (str): The title of the task (1-200 characters)
            description (str): The optional description of the task (0-1000 characters)

        Returns:
            Optional[Task]: The created task if valid, None otherwise
        """
        # Validate title length
        if not (1 <= len(title) <= 200):
            return None

        # Validate description length
        if not (0 <= len(description) <= 1000):
            return None

        # Create and add the task
        task = Task(id=0, title=title, description=description, completed=False)
        return self.repository.add_task(task)

    def list_tasks(self) -> List[Task]:
        """
        List all tasks.

        Returns:
            List[Task]: A list of all tasks
        """
        return self.repository.get_all_tasks()

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update an existing task.

        Args:
            task_id (int): The ID of the task to update
            title (Optional[str]): New title if provided
            description (Optional[str]): New description if provided

        Returns:
            bool: True if the task was updated, False otherwise
        """
        # Get the existing task
        existing_task = self.repository.get_task_by_id(task_id)
        if not existing_task:
            return False

        # Use existing values if new values are not provided
        new_title = title if title is not None else existing_task.title
        new_description = description if description is not None else existing_task.description

        # Validate title length if provided
        if title is not None and not (1 <= len(title) <= 200):
            return False

        # Validate description length if provided
        if description is not None and not (0 <= len(description) <= 1000):
            return False

        # Update the task
        updated_task = Task(
            id=task_id,
            title=new_title,
            description=new_description,
            completed=existing_task.completed
        )

        return self.repository.update_task(updated_task)

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was deleted, False otherwise
        """
        return self.repository.delete_task(task_id)

    def toggle_task_status(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task.

        Args:
            task_id (int): The ID of the task to toggle

        Returns:
            bool: True if the task status was toggled, False otherwise
        """
        # Get the existing task
        existing_task = self.repository.get_task_by_id(task_id)
        if not existing_task:
            return False

        # Create updated task with toggled status
        updated_task = Task(
            id=task_id,
            title=existing_task.title,
            description=existing_task.description,
            completed=not existing_task.completed
        )

        return self.repository.update_task(updated_task)

    def search_tasks(self, query: str) -> List[Task]:
        """
        Search for tasks that match the query.

        Args:
            query (str): The search query

        Returns:
            List[Task]: List of tasks that match the query
        """
        return self.repository.search_tasks(query)

    def sort_tasks(self, sort_key: str = 'id', reverse: bool = False) -> List[Task]:
        """
        Sort tasks based on the specified key.

        Args:
            sort_key (str): The attribute to sort by ('id', 'title', 'completed')
            reverse (bool): Whether to sort in descending order

        Returns:
            List[Task]: List of tasks sorted by the specified key
        """
        return self.repository.sort_tasks(sort_key, reverse)