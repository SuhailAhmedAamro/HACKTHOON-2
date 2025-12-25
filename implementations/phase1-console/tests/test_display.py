"""Tests for display functions."""

import pytest
from io import StringIO
from unittest.mock import patch
from src.display import (
    print_success,
    print_error,
    print_info,
    display_todos,
    display_todo_details,
    confirm_delete
)
from src.models import Todo


def test_print_success(capsys):
    """Test printing success messages."""
    print_success("Test success message")
    # Just verify it doesn't crash
    # Rich output is hard to test exactly


def test_print_error(capsys):
    """Test printing error messages."""
    print_error("Test error message")
    # Just verify it doesn't crash


def test_print_info(capsys):
    """Test printing info messages."""
    print_info("Test info message")
    # Just verify it doesn't crash


def test_display_todos_empty(capsys):
    """Test displaying empty todo list."""
    display_todos([])
    # Should show "No todos found" message


def test_display_todos_single(capsys):
    """Test displaying a single todo."""
    todo = Todo(title="Test todo", description="Test description")
    display_todos([todo])
    # Just verify it doesn't crash


def test_display_todos_multiple(capsys):
    """Test displaying multiple todos."""
    todos = [
        Todo(title="Todo 1", description="Desc 1", completed=False),
        Todo(title="Todo 2", description="Desc 2", completed=True),
        Todo(title="Todo 3", description="Desc 3", completed=False),
    ]
    display_todos(todos)
    # Just verify it doesn't crash


def test_display_todos_long_title(capsys):
    """Test displaying todo with very long title."""
    long_title = "a" * 100
    todo = Todo(title=long_title, description="Test")
    display_todos([todo])
    # Should truncate long titles


def test_display_todo_details(capsys):
    """Test displaying detailed todo view."""
    todo = Todo(
        title="Test todo",
        description="Test description",
        completed=False
    )
    display_todo_details(todo)
    # Just verify it doesn't crash


def test_display_todo_details_completed(capsys):
    """Test displaying completed todo details."""
    todo = Todo(
        title="Test todo",
        description="Test description",
        completed=True
    )
    display_todo_details(todo)
    # Just verify it doesn't crash


def test_display_todo_details_no_description(capsys):
    """Test displaying todo with no description."""
    todo = Todo(title="Test todo", description="")
    display_todo_details(todo)
    # Just verify it doesn't crash


@patch('src.display.Confirm.ask')
def test_confirm_delete_yes(mock_confirm):
    """Test confirm delete when user says yes."""
    mock_confirm.return_value = True
    assert confirm_delete() is True


@patch('src.display.Confirm.ask')
def test_confirm_delete_no(mock_confirm):
    """Test confirm delete when user says no."""
    mock_confirm.return_value = False
    assert confirm_delete() is False
