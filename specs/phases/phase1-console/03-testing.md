# Phase I: Testing Requirements

## Overview
Comprehensive testing strategy for the console todo application.

## Testing Framework
- **pytest**: Main testing framework
- **pytest-cov**: Code coverage
- **freezegun**: Time mocking

## Test Structure
```
tests/
├── __init__.py
├── test_todo_manager.py      # Business logic tests
├── test_cli_parser.py         # CLI parsing tests
├── test_integration.py        # End-to-end tests
└── conftest.py                # Fixtures
```

## Unit Tests

### test_todo_manager.py
```python
def test_create_todo():
    """Test creating a new todo"""
    manager = TodoManager()
    todo = manager.create("Buy milk", "Whole milk")
    assert todo.title == "Buy milk"
    assert todo.completed == False
    assert todo.id is not None

def test_list_todos():
    """Test listing all todos"""
    # Test empty list
    # Test with todos
    # Test filtering

def test_update_todo():
    """Test updating a todo"""
    # Test successful update
    # Test invalid ID
    # Test partial update

def test_complete_todo():
    """Test marking todo as complete"""
    # Test completion
    # Test already completed

def test_delete_todo():
    """Test deleting a todo"""
    # Test successful delete
    # Test invalid ID
```

### test_cli_parser.py
```python
def test_parse_add_command():
    """Test parsing add command"""
    args = parse_args(["add", "Buy milk"])
    assert args.command == "add"
    assert args.title == "Buy milk"

def test_parse_list_command():
    """Test parsing list command with filters"""
    # Test basic list
    # Test with --completed
    # Test with --pending

def test_invalid_command():
    """Test handling invalid commands"""
    with pytest.raises(SystemExit):
        parse_args(["invalid"])
```

### test_integration.py
```python
def test_full_todo_lifecycle():
    """Test complete workflow: create, update, complete, delete"""
    # Create todo
    # List and verify
    # Update todo
    # Complete todo
    # Delete todo
    # Verify empty list

def test_multiple_todos():
    """Test managing multiple todos"""
    # Create 3 todos
    # List all
    # Filter completed
    # Filter pending
```

## Test Coverage Requirements
- Minimum 80% code coverage
- 100% coverage for critical paths (CRUD operations)
- All error handling paths tested

## Running Tests
```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific test file
pytest tests/test_todo_manager.py

# Run with verbose output
pytest -v

# Run and show print statements
pytest -s
```

## Fixtures (conftest.py)
```python
import pytest
from src.todo_manager import TodoManager

@pytest.fixture
def manager():
    """Provide fresh TodoManager instance"""
    return TodoManager()

@pytest.fixture
def sample_todo(manager):
    """Provide a sample todo"""
    return manager.create("Sample task", "Sample description")

@pytest.fixture
def populated_manager(manager):
    """Provide manager with sample todos"""
    manager.create("Todo 1", "Description 1")
    manager.create("Todo 2", "Description 2")
    manager.create("Todo 3", "Description 3")
    return manager
```

## Edge Cases to Test
- Empty title
- Very long title (201+ chars)
- Very long description (1001+ chars)
- Invalid UUID
- Deleting non-existent todo
- Updating non-existent todo
- Special characters in title/description
- Unicode characters

## Performance Tests
```python
def test_large_number_of_todos():
    """Test with 1000 todos"""
    manager = TodoManager()
    for i in range(1000):
        manager.create(f"Todo {i}", f"Description {i}")
    assert len(manager.list()) == 1000
```

## Continuous Integration
- Tests run on every commit
- Require passing tests before merge
- Generate coverage reports

## Success Criteria
- All tests pass
- 80%+ code coverage
- No test warnings
- Fast execution (<5 seconds)
