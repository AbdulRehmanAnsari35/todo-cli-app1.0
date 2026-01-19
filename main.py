"""
Main entry point for the Todo In-Memory Python Console App.
"""
from repository import InMemoryTaskRepository
from services import TaskService
from cli import run_cli_loop


def main():
    """Main function to initialize and run the Todo Console App."""
    # Initialize repository
    repository = InMemoryTaskRepository()

    # Initialize service with repository
    service = TaskService(repository)

    # Start the CLI loop
    run_cli_loop(service)


if __name__ == "__main__":
    main()