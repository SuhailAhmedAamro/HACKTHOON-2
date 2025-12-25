"""Tests for TodoManager class."""

import pytest
from src.todo_manager import TodoManager
from src.models import Todo


def test_create_todo(manager):
    """Test creating a new todo."""
    todo = manager.create("Buy milk", "Whole milk")
    assert todo.title == "Buy milk"
    assert todo.description == "Whole milk"
    assert todo.completed is False
    assert todo.id is not None
    assert len(manager.todos) == 1


def test_create_todo_without_description(manager):
    """Test creating a todo without description."""
    todo = manager.create("Buy milk")
    assert todo.title == "Buy milk"
    assert todo.description == ""
    assert todo.completed is False


def test_create_todo_empty_title(manager):
    """Test creating a todo with empty title fails."""
    with pytest.raises(ValueError, match="Title is required"):
        manager.create("")


def test_create_todo_whitespace_title(manager):
    """Test creating a todo with whitespace-only title fails."""
    with pytest.raises(ValueError, match="Title is required"):
        manager.create("   ")


def test_create_todo_title_too_long(manager):
    """Test creating a todo with title exceeding 200 chars fails."""
    long_title = "a" * 201
    with pytest.raises(ValueError, match="cannot exceed 200 characters"):
        manager.create(long_title)


def test_create_todo_description_too_long(manager):
    """Test creating a todo with description exceeding 1000 chars fails."""
    long_desc = "a" * 1001
    with pytest.raises(ValueError, match="cannot exceed 1000 characters"):
        manager.create("Valid title", long_desc)


def test_list_todos_empty(manager):
    """Test listing todos when empty."""
    todos = manager.list()
    assert todos == []


def test_list_todos(populated_manager):
    """Test listing all todos."""
    todos = populated_manager.list()
    assert len(todos) == 3
    # Should be sorted by creation date (newest first)
    assert todos[0].title == "Todo 3"
    assert todos[1].title == "Todo 2"
    assert todos[2].title == "Todo 1"


def test_list_completed_todos(manager):
    """Test listing only completed todos."""
    todo1 = manager.create("Todo 1", "Desc 1")
    todo2 = manager.create("Todo 2", "Desc 2")
    todo3 = manager.create("Todo 3", "Desc 3")

    manager.complete(todo1.id)
    manager.complete(todo3.id)

    completed = manager.list(completed=True)
    assert len(completed) == 2
    assert all(t.completed for t in completed)


def test_list_pending_todos(manager):
    """Test listing only pending todos."""
    todo1 = manager.create("Todo 1", "Desc 1")
    todo2 = manager.create("Todo 2", "Desc 2")
    todo3 = manager.create("Todo 3", "Desc 3")

    manager.complete(todo1.id)

    pending = manager.list(completed=False)
    assert len(pending) == 2
    assert all(not t.completed for t in pending)


def test_get_todo(sample_todo):
    """Test getting a specific todo by ID."""
    manager, todo = sample_todo
    retrieved = manager.get(todo.id)
    assert retrieved.id == todo.id
    assert retrieved.title == todo.title


def test_get_todo_invalid_id(manager):
    """Test getting a todo with invalid ID fails."""
    with pytest.raises(ValueError, match="Todo not found"):
        manager.get("invalid-id")


def test_update_todo_title(sample_todo):
    """Test updating a todo's title."""
    manager, todo = sample_todo
    updated = manager.update(todo.id, title="New title")
    assert updated.title == "New title"
    assert updated.description == todo.description
    assert updated.updated_at > todo.created_at


def test_update_todo_description(sample_todo):
    """Test updating a todo's description."""
    manager, todo = sample_todo
    updated = manager.update(todo.id, description="New description")
    assert updated.title == todo.title
    assert updated.description == "New description"


def test_update_todo_both(sample_todo):
    """Test updating both title and description."""
    manager, todo = sample_todo
    updated = manager.update(todo.id, title="New title", description="New desc")
    assert updated.title == "New title"
    assert updated.description == "New desc"


def test_update_todo_empty_title(sample_todo):
    """Test updating with empty title fails."""
    manager, todo = sample_todo
    with pytest.raises(ValueError, match="cannot be empty"):
        manager.update(todo.id, title="")


def test_update_todo_title_too_long(sample_todo):
    """Test updating with too long title fails."""
    manager, todo = sample_todo
    long_title = "a" * 201
    with pytest.raises(ValueError, match="cannot exceed 200 characters"):
        manager.update(todo.id, title=long_title)


def test_update_todo_invalid_id(manager):
    """Test updating a non-existent todo fails."""
    with pytest.raises(ValueError, match="Todo not found"):
        manager.update("invalid-id", title="New title")


def test_complete_todo(sample_todo):
    """Test marking a todo as completed."""
    manager, todo = sample_todo
    assert todo.completed is False

    completed = manager.complete(todo.id)
    assert completed.completed is True
    assert completed.updated_at > todo.created_at


def test_complete_already_completed_todo(sample_todo):
    """Test completing an already completed todo."""
    manager, todo = sample_todo
    manager.complete(todo.id)
    # Should work without error
    completed = manager.complete(todo.id)
    assert completed.completed is True


def test_complete_todo_invalid_id(manager):
    """Test completing a non-existent todo fails."""
    with pytest.raises(ValueError, match="Todo not found"):
        manager.complete("invalid-id")


def test_delete_todo(sample_todo):
    """Test deleting a todo."""
    manager, todo = sample_todo
    assert len(manager.todos) == 1

    result = manager.delete(todo.id)
    assert result is True
    assert len(manager.todos) == 0


def test_delete_todo_invalid_id(manager):
    """Test deleting a non-existent todo fails."""
    with pytest.raises(ValueError, match="Todo not found"):
        manager.delete("invalid-id")


def test_full_lifecycle(manager):
    """Test complete todo lifecycle: create, update, complete, delete."""
    # Create
    todo = manager.create("Buy groceries", "Milk, eggs, bread")
    assert len(manager.todos) == 1

    # List
    todos = manager.list()
    assert len(todos) == 1

    # Update
    manager.update(todo.id, title="Buy groceries and cook")
    updated = manager.get(todo.id)
    assert updated.title == "Buy groceries and cook"

    # Complete
    manager.complete(todo.id)
    completed_todo = manager.get(todo.id)
    assert completed_todo.completed is True

    # Delete
    manager.delete(todo.id)
    assert len(manager.todos) == 0


def test_multiple_todos(manager):
    """Test managing multiple todos."""
    # Create 3 todos
    todo1 = manager.create("Todo 1", "Desc 1")
    todo2 = manager.create("Todo 2", "Desc 2")
    todo3 = manager.create("Todo 3", "Desc 3")

    # List all
    all_todos = manager.list()
    assert len(all_todos) == 3

    # Complete one
    manager.complete(todo2.id)

    # Filter completed
    completed = manager.list(completed=True)
    assert len(completed) == 1
    assert completed[0].id == todo2.id

    # Filter pending
    pending = manager.list(completed=False)
    assert len(pending) == 2
