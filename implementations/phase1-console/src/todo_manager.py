"""Todo manager with CRUD operations."""

from datetime import datetime
from typing import List, Optional
from .models import Todo


class TodoManager:
    """Manages todo items with in-memory storage."""

    def __init__(self):
        """Initialize the todo manager with empty storage."""
        self.todos: List[Todo] = []

    def create(self, title: str, description: str = "") -> Todo:
        """
        Create a new todo item.

        Args:
            title: Todo title (required, max 200 chars)
            description: Todo description (optional, max 1000 chars)

        Returns:
            The created Todo object

        Raises:
            ValueError: If title is empty or exceeds limits
        """
        if not title or not title.strip():
            raise ValueError("Title is required")

        title = title.strip()
        description = description.strip()

        if len(title) > 200:
            raise ValueError("Title cannot exceed 200 characters")
        if len(description) > 1000:
            raise ValueError("Description cannot exceed 1000 characters")

        todo = Todo(
            title=title,
            description=description,
            completed=False
        )
        self.todos.append(todo)
        return todo

    def list(self, completed: Optional[bool] = None) -> List[Todo]:
        """
        List all todos, optionally filtered by completion status.

        Args:
            completed: If True, show only completed. If False, show only pending.
                      If None, show all todos.

        Returns:
            List of Todo objects sorted by creation date (newest first)
        """
        if completed is None:
            filtered = self.todos
        else:
            filtered = [t for t in self.todos if t.completed == completed]

        # Sort by created_at descending (newest first)
        return sorted(filtered, key=lambda t: t.created_at, reverse=True)

    def get(self, todo_id: str) -> Todo:
        """
        Get a specific todo by ID.

        Args:
            todo_id: The UUID of the todo

        Returns:
            The Todo object

        Raises:
            ValueError: If todo not found
        """
        for todo in self.todos:
            if todo.id == todo_id:
                return todo
        raise ValueError(f"Todo not found (ID: {todo_id[:8]})")

    def update(
        self,
        todo_id: str,
        title: Optional[str] = None,
        description: Optional[str] = None
    ) -> Todo:
        """
        Update a todo's title and/or description.

        Args:
            todo_id: The UUID of the todo
            title: New title (optional)
            description: New description (optional)

        Returns:
            The updated Todo object

        Raises:
            ValueError: If todo not found or validation fails
        """
        todo = self.get(todo_id)

        if title is not None:
            title = title.strip()
            if not title:
                raise ValueError("Title cannot be empty")
            if len(title) > 200:
                raise ValueError("Title cannot exceed 200 characters")
            todo.title = title

        if description is not None:
            description = description.strip()
            if len(description) > 1000:
                raise ValueError("Description cannot exceed 1000 characters")
            todo.description = description

        todo.updated_at = datetime.utcnow()
        return todo

    def complete(self, todo_id: str) -> Todo:
        """
        Mark a todo as completed.

        Args:
            todo_id: The UUID of the todo

        Returns:
            The updated Todo object

        Raises:
            ValueError: If todo not found
        """
        todo = self.get(todo_id)
        todo.completed = True
        todo.updated_at = datetime.utcnow()
        return todo

    def delete(self, todo_id: str) -> bool:
        """
        Delete a todo.

        Args:
            todo_id: The UUID of the todo

        Returns:
            True if deleted successfully

        Raises:
            ValueError: If todo not found
        """
        todo = self.get(todo_id)
        self.todos.remove(todo)
        return True
