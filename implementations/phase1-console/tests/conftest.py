"""Pytest fixtures for testing."""

import pytest
from src.todo_manager import TodoManager


@pytest.fixture
def manager():
    """Provide a fresh TodoManager instance."""
    return TodoManager()


@pytest.fixture
def sample_todo(manager):
    """Provide a manager with one sample todo."""
    todo = manager.create("Sample task", "Sample description")
    return manager, todo


@pytest.fixture
def populated_manager(manager):
    """Provide a manager with multiple sample todos."""
    manager.create("Todo 1", "Description 1")
    manager.create("Todo 2", "Description 2")
    manager.create("Todo 3", "Description 3")
    return manager
