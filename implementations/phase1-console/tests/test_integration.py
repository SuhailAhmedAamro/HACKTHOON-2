"""Integration tests for the todo application."""

import pytest
from src.todo_manager import TodoManager


def test_full_todo_lifecycle():
    """Test complete workflow: create, update, complete, delete."""
    manager = TodoManager()

    # Create todo
    todo = manager.create("Buy groceries", "Milk, eggs, bread")
    assert len(manager.todos) == 1

    # List and verify
    todos = manager.list()
    assert len(todos) == 1
    assert todos[0].title == "Buy groceries"

    # Update todo
    manager.update(todo.id, title="Buy groceries and cook dinner")
    updated = manager.get(todo.id)
    assert updated.title == "Buy groceries and cook dinner"

    # Complete todo
    manager.complete(todo.id)
    completed = manager.get(todo.id)
    assert completed.completed is True

    # Delete todo
    manager.delete(todo.id)
    assert len(manager.todos) == 0


def test_multiple_todos_workflow():
    """Test managing multiple todos."""
    manager = TodoManager()

    # Create 3 todos
    todo1 = manager.create("Todo 1", "Description 1")
    todo2 = manager.create("Todo 2", "Description 2")
    todo3 = manager.create("Todo 3", "Description 3")

    # List all
    all_todos = manager.list()
    assert len(all_todos) == 3

    # Complete two todos
    manager.complete(todo1.id)
    manager.complete(todo3.id)

    # Filter completed
    completed = manager.list(completed=True)
    assert len(completed) == 2
    assert all(t.completed for t in completed)

    # Filter pending
    pending = manager.list(completed=False)
    assert len(pending) == 1
    assert pending[0].id == todo2.id
    assert not pending[0].completed

    # Update pending todo
    manager.update(todo2.id, description="Updated description")
    updated = manager.get(todo2.id)
    assert updated.description == "Updated description"

    # Delete all todos
    manager.delete(todo1.id)
    manager.delete(todo2.id)
    manager.delete(todo3.id)

    # Verify empty
    assert len(manager.todos) == 0


def test_create_and_filter_todos():
    """Test creating todos and filtering by status."""
    manager = TodoManager()

    # Create mix of todos
    completed_todos = []
    pending_todos = []

    for i in range(5):
        todo = manager.create(f"Todo {i}", f"Description {i}")
        if i % 2 == 0:
            manager.complete(todo.id)
            completed_todos.append(todo.id)
        else:
            pending_todos.append(todo.id)

    # Check counts
    assert len(manager.list()) == 5
    assert len(manager.list(completed=True)) == 3
    assert len(manager.list(completed=False)) == 2


def test_error_recovery():
    """Test that errors don't corrupt the data."""
    manager = TodoManager()

    # Create valid todo
    todo1 = manager.create("Valid todo", "Valid description")

    # Try to create invalid todo
    with pytest.raises(ValueError):
        manager.create("")  # Empty title

    # Verify first todo is still there
    assert len(manager.todos) == 1
    assert manager.get(todo1.id).title == "Valid todo"

    # Try to update with invalid data
    with pytest.raises(ValueError):
        manager.update(todo1.id, title="")  # Empty title

    # Verify todo wasn't corrupted
    todo = manager.get(todo1.id)
    assert todo.title == "Valid todo"

    # Try to operate on non-existent todo
    with pytest.raises(ValueError):
        manager.delete("invalid-id")

    # Verify existing todo is still there
    assert len(manager.todos) == 1


def test_sorting_by_creation_date():
    """Test that todos are sorted by creation date (newest first)."""
    manager = TodoManager()

    # Create todos with delays to ensure different timestamps
    import time

    todo1 = manager.create("First", "Created first")
    time.sleep(0.01)
    todo2 = manager.create("Second", "Created second")
    time.sleep(0.01)
    todo3 = manager.create("Third", "Created third")

    # List should be sorted newest first
    todos = manager.list()
    assert todos[0].id == todo3.id
    assert todos[1].id == todo2.id
    assert todos[2].id == todo1.id


def test_update_preserves_other_fields():
    """Test that updating doesn't affect other fields."""
    manager = TodoManager()

    todo = manager.create("Original title", "Original description")
    original_id = todo.id
    original_created = todo.created_at
    original_completed = todo.completed

    # Update only title
    manager.update(todo.id, title="New title")
    updated = manager.get(todo.id)

    assert updated.id == original_id
    assert updated.created_at == original_created
    assert updated.completed == original_completed
    assert updated.description == "Original description"
    assert updated.title == "New title"
    assert updated.updated_at > original_created


def test_complete_updates_timestamp():
    """Test that completing a todo updates the timestamp."""
    manager = TodoManager()

    todo = manager.create("Test", "Test")
    original_updated = todo.updated_at

    import time
    time.sleep(0.01)

    manager.complete(todo.id)
    completed = manager.get(todo.id)

    assert completed.updated_at > original_updated


def test_large_number_of_todos():
    """Test with many todos."""
    manager = TodoManager()

    # Create 100 todos
    for i in range(100):
        manager.create(f"Todo {i}", f"Description {i}")

    # Verify count
    assert len(manager.list()) == 100

    # Complete half
    todos = manager.list()
    for i, todo in enumerate(todos):
        if i % 2 == 0:
            manager.complete(todo.id)

    # Verify filtering
    assert len(manager.list(completed=True)) == 50
    assert len(manager.list(completed=False)) == 50

    # Delete all
    todos = manager.list()
    for todo in todos:
        manager.delete(todo.id)

    assert len(manager.todos) == 0
