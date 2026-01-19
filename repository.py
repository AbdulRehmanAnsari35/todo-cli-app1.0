"""
Repository for the Todo In-Memory Python Console App.
Handles in-memory storage and retrieval of tasks.
"""
from typing import Dict, List, Optional
from models import Task


class InMemoryTaskRepository:
    """
    Repository class for managing tasks in memory.
    Implements in-memory storage with auto-incrementing IDs.
    """

    def __init__(self):
        """Initialize the repository with an empty task list and ID counter."""
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, task: Task) -> Task:
        """
        Add a new task to the repository with an auto-incremented ID.

        Args:
            task (Task): The task to add

        Returns:
            Task: The task with assigned ID
        """
        task.id = self._next_id
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks from the repository.

        Returns:
            List[Task]: A list of all tasks
        """
        return list(self._tasks.values())

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID.

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Optional[Task]: The task if found, None otherwise
        """
        return self._tasks.get(task_id)

    def update_task(self, task: Task) -> bool:
        """
        Update an existing task in the repository.

        Args:
            task (Task): The task with updated information

        Returns:
            bool: True if the task was updated, False if it didn't exist
        """
        if task.id in self._tasks:
            self._tasks[task.id] = task
            return True
        return False

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task from the repository by its ID.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was deleted, False if it didn't exist
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def search_tasks(self, query: str) -> List[Task]:
        """
        Search for tasks that match the query.

        Args:
            query (str): The search query

        Returns:
            List[Task]: List of tasks that match the query
        """
        matching_tasks = []
        for task in self._tasks.values():
            if task.matches_search(query):
                matching_tasks.append(task)
        return matching_tasks

    def sort_tasks(self, sort_key: str = 'id', reverse: bool = False) -> List[Task]:
        """
        Sort tasks based on the specified key.

        Args:
            sort_key (str): The attribute to sort by ('id', 'title', 'completed')
            reverse (bool): Whether to sort in descending order

        Returns:
            List[Task]: List of tasks sorted by the specified key
        """
        if sort_key == 'id':
            return sorted(self._tasks.values(), key=lambda t: t.id, reverse=reverse)
        elif sort_key == 'title':
            return sorted(self._tasks.values(), key=lambda t: t.title.lower(), reverse=reverse)
        elif sort_key == 'completed':
            return sorted(self._tasks.values(), key=lambda t: t.completed, reverse=reverse)
        else:
            # Default to sorting by ID
            return sorted(self._tasks.values(), key=lambda t: t.id, reverse=reverse)