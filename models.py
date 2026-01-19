"""
Models for the Todo In-Memory Python Console App.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo item with id, title, description, and completion status.

    Attributes:
        id (int): Unique identifier for the task (auto-increment, unique)
        title (str): Required title of the task (1-200 characters)
        description (str): Optional description of the task (0-1000 characters)
        completed (bool): Boolean indicating if the task is completed (default: False)
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False

    def __str__(self) -> str:
        """
        Returns a readable string representation of the task.

        Returns:
            str: Formatted string showing task ID, title, and completion status
        """
        status = "✓" if self.completed else "○"
        return f"{self.id:3d} | {self.title[:50]:<50.50} | {status:<3} | {self.description[:30]:<30.30}"

    def matches_search(self, query: str) -> bool:
        """
        Check if the task matches the search query.

        Args:
            query (str): The search query to match against

        Returns:
            bool: True if the task matches the query, False otherwise
        """
        query_lower = query.lower()
        return (
            query_lower in self.title.lower() or
            query_lower in self.description.lower() or
            query_lower in str(self.id)
        )