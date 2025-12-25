"""Tests for main application entry point."""

import pytest
from unittest.mock import patch, MagicMock
from src.main import (
    find_todo_by_partial_id,
    handle_add,
    handle_list,
    handle_view,
    handle_update,
    handle_complete,
    handle_delete,
    main,
    manager
)


@pytest.fixture(autouse=True)
def reset_manager():
    """Reset the manager before each test."""
    manager.todos.clear()
    yield
    manager.todos.clear()


def test_find_todo_by_partial_id():
    """Test finding todo by partial ID."""
    todo = manager.create("Test", "Description")
    full_id = todo.id
    partial_id = full_id[:8]

    found_id = find_todo_by_partial_id(partial_id)
    assert found_id == full_id


def test_find_todo_by_full_id():
    """Test finding todo by full ID."""
    todo = manager.create("Test", "Description")
    found_id = find_todo_by_partial_id(todo.id)
    assert found_id == todo.id


def test_find_todo_by_partial_id_not_found():
    """Test finding non-existent todo raises error."""
    with pytest.raises(ValueError, match="Todo not found"):
        find_todo_by_partial_id("nonexistent")


def test_handle_add_success():
    """Test successful add command."""
    args = MagicMock()
    args.title = "Test todo"
    args.description = "Test description"

    with patch('src.main.print_success') as mock_success:
        handle_add(args)
        mock_success.assert_called_once()

    assert len(manager.todos) == 1
    assert manager.todos[0].title == "Test todo"


def test_handle_add_empty_title():
    """Test add with empty title."""
    args = MagicMock()
    args.title = ""
    args.description = "Test"

    with patch('src.main.print_error') as mock_error:
        with pytest.raises(SystemExit):
            handle_add(args)
        mock_error.assert_called_once()


def test_handle_list_all():
    """Test list all todos."""
    manager.create("Todo 1", "Desc 1")
    manager.create("Todo 2", "Desc 2")

    args = MagicMock()
    args.completed = False
    args.pending = False

    with patch('src.main.display_todos') as mock_display:
        handle_list(args)
        mock_display.assert_called_once()


def test_handle_list_completed():
    """Test list completed todos."""
    todo1 = manager.create("Todo 1", "Desc 1")
    todo2 = manager.create("Todo 2", "Desc 2")
    manager.complete(todo1.id)

    args = MagicMock()
    args.completed = True
    args.pending = False

    with patch('src.main.display_todos') as mock_display:
        handle_list(args)
        mock_display.assert_called_once()


def test_handle_list_pending():
    """Test list pending todos."""
    todo1 = manager.create("Todo 1", "Desc 1")
    manager.create("Todo 2", "Desc 2")
    manager.complete(todo1.id)

    args = MagicMock()
    args.completed = False
    args.pending = True

    with patch('src.main.display_todos') as mock_display:
        handle_list(args)
        mock_display.assert_called_once()


def test_handle_view_success():
    """Test successful view command."""
    todo = manager.create("Test", "Description")

    args = MagicMock()
    args.id = todo.id[:8]

    with patch('src.main.display_todo_details') as mock_display:
        handle_view(args)
        mock_display.assert_called_once()


def test_handle_view_not_found():
    """Test view with invalid ID."""
    args = MagicMock()
    args.id = "invalid"

    with patch('src.main.print_error') as mock_error:
        with pytest.raises(SystemExit):
            handle_view(args)
        mock_error.assert_called_once()


def test_handle_update_title():
    """Test update todo title."""
    todo = manager.create("Original", "Description")

    args = MagicMock()
    args.id = todo.id[:8]
    args.title = "Updated"
    args.description = None

    with patch('src.main.print_success') as mock_success:
        handle_update(args)
        mock_success.assert_called_once()

    assert manager.get(todo.id).title == "Updated"


def test_handle_update_description():
    """Test update todo description."""
    todo = manager.create("Title", "Original")

    args = MagicMock()
    args.id = todo.id[:8]
    args.title = None
    args.description = "Updated"

    with patch('src.main.print_success') as mock_success:
        handle_update(args)
        mock_success.assert_called_once()

    assert manager.get(todo.id).description == "Updated"


def test_handle_update_no_changes():
    """Test update with no changes."""
    todo = manager.create("Title", "Description")

    args = MagicMock()
    args.id = todo.id[:8]
    args.title = None
    args.description = None

    with patch('src.main.print_error') as mock_error:
        with pytest.raises(SystemExit):
            handle_update(args)
        mock_error.assert_called_once()


def test_handle_complete_success():
    """Test successful complete command."""
    todo = manager.create("Test", "Description")

    args = MagicMock()
    args.id = todo.id[:8]

    with patch('src.main.print_success') as mock_success:
        handle_complete(args)
        mock_success.assert_called_once()

    assert manager.get(todo.id).completed is True


def test_handle_complete_not_found():
    """Test complete with invalid ID."""
    args = MagicMock()
    args.id = "invalid"

    with patch('src.main.print_error') as mock_error:
        with pytest.raises(SystemExit):
            handle_complete(args)
        mock_error.assert_called_once()


def test_handle_delete_confirmed():
    """Test delete with confirmation."""
    todo = manager.create("Test", "Description")

    args = MagicMock()
    args.id = todo.id[:8]

    with patch('src.main.display_todo_details'), \
         patch('src.main.confirm_delete', return_value=True), \
         patch('src.main.print_success') as mock_success:
        handle_delete(args)
        mock_success.assert_called_once()

    assert len(manager.todos) == 0


def test_handle_delete_cancelled():
    """Test delete cancelled by user."""
    todo = manager.create("Test", "Description")

    args = MagicMock()
    args.id = todo.id[:8]

    with patch('src.main.display_todo_details'), \
         patch('src.main.confirm_delete', return_value=False), \
         patch('src.main.print_error') as mock_error:
        with pytest.raises(SystemExit):
            handle_delete(args)
        mock_error.assert_called_once()

    # Todo should still exist
    assert len(manager.todos) == 1


def test_handle_delete_not_found():
    """Test delete with invalid ID."""
    args = MagicMock()
    args.id = "invalid"

    with patch('src.main.print_error') as mock_error:
        with pytest.raises(SystemExit):
            handle_delete(args)
        mock_error.assert_called_once()


@patch('src.main.parse_args')
@patch('src.main.handle_add')
def test_main_add_command(mock_handle_add, mock_parse_args):
    """Test main with add command."""
    args = MagicMock()
    args.command = "add"
    mock_parse_args.return_value = args

    main()
    mock_handle_add.assert_called_once_with(args)


@patch('src.main.parse_args')
@patch('src.main.handle_list')
def test_main_list_command(mock_handle_list, mock_parse_args):
    """Test main with list command."""
    args = MagicMock()
    args.command = "list"
    mock_parse_args.return_value = args

    main()
    mock_handle_list.assert_called_once_with(args)


@patch('src.main.parse_args')
@patch('src.main.handle_view')
def test_main_view_command(mock_handle_view, mock_parse_args):
    """Test main with view command."""
    args = MagicMock()
    args.command = "view"
    mock_parse_args.return_value = args

    main()
    mock_handle_view.assert_called_once_with(args)


@patch('src.main.parse_args')
@patch('src.main.handle_update')
def test_main_update_command(mock_handle_update, mock_parse_args):
    """Test main with update command."""
    args = MagicMock()
    args.command = "update"
    mock_parse_args.return_value = args

    main()
    mock_handle_update.assert_called_once_with(args)


@patch('src.main.parse_args')
@patch('src.main.handle_complete')
def test_main_complete_command(mock_handle_complete, mock_parse_args):
    """Test main with complete command."""
    args = MagicMock()
    args.command = "complete"
    mock_parse_args.return_value = args

    main()
    mock_handle_complete.assert_called_once_with(args)


@patch('src.main.parse_args')
@patch('src.main.handle_delete')
def test_main_delete_command(mock_handle_delete, mock_parse_args):
    """Test main with delete command."""
    args = MagicMock()
    args.command = "delete"
    mock_parse_args.return_value = args

    main()
    mock_handle_delete.assert_called_once_with(args)


@patch('src.main.parse_args')
@patch('src.main.print_error')
def test_main_invalid_command(mock_print_error, mock_parse_args):
    """Test main with invalid command."""
    args = MagicMock()
    args.command = "invalid"
    mock_parse_args.return_value = args

    with pytest.raises(SystemExit):
        main()
    mock_print_error.assert_called_once()
