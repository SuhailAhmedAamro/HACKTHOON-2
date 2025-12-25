# Phase I: Console Todo Application

A Python command-line todo application with beautiful formatting and in-memory storage.

## Features
- Create, read, update, and delete todos
- Mark todos as complete
- Filter by completion status
- Beautiful table formatting with Rich
- Comprehensive error handling
- Full test coverage

## Requirements
- Python 3.11 or higher
- pip

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/hackathon-todo.git
cd hackathon-todo/implementations/phase1-console
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Add a Todo
```bash
python -m src.main add "Buy groceries" --description "Milk, eggs, bread"
```

### List Todos
```bash
# List all todos
python -m src.main list

# List only completed todos
python -m src.main list --completed

# List only pending todos
python -m src.main list --pending
```

### View Todo Details
```bash
python -m src.main view <todo-id>
```

### Update a Todo
```bash
python -m src.main update <todo-id> --title "New title" --description "New description"
```

### Complete a Todo
```bash
python -m src.main complete <todo-id>
```

### Delete a Todo
```bash
python -m src.main delete <todo-id>
```

### Help
```bash
python -m src.main --help
```

## Example Session

```bash
$ python -m src.main add "Buy groceries"
✓ Todo created successfully! (ID: a1b2c3d4)

$ python -m src.main add "Finish homework" --description "Math and Science"
✓ Todo created successfully! (ID: e5f6g7h8)

$ python -m src.main list
┌──────────┬──────────────────┬─────────┬──────────────────┐
│ ID       │ Title            │ Status  │ Created          │
├──────────┼──────────────────┼─────────┼──────────────────┤
│ e5f6g7h8 │ Finish homework  │ Pending │ 2025-12-25 10:30 │
│ a1b2c3d4 │ Buy groceries    │ Pending │ 2025-12-25 10:00 │
└──────────┴──────────────────┴─────────┴──────────────────┘

Total: 2 todos (2 pending, 0 completed)

$ python -m src.main complete e5f6g7h8
✓ Todo marked as completed!

$ python -m src.main list
┌──────────┬──────────────────┬───────────┬──────────────────┐
│ ID       │ Title            │ Status    │ Created          │
├──────────┼──────────────────┼───────────┼──────────────────┤
│ e5f6g7h8 │ Finish homework  │ Completed │ 2025-12-25 10:30 │
│ a1b2c3d4 │ Buy groceries    │ Pending   │ 2025-12-25 10:00 │
└──────────┴──────────────────┴───────────┴──────────────────┘

Total: 2 todos (1 pending, 1 completed)
```

## Development

### Running Tests
```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific test file
pytest tests/test_todo_manager.py

# Run with verbose output
pytest -v
```

### Code Coverage
View coverage report by opening `htmlcov/index.html` after running tests with coverage.

## Project Structure
```
phase1-console/
├── src/
│   ├── __init__.py
│   ├── main.py              # CLI entry point
│   ├── todo_manager.py      # Business logic
│   ├── cli_parser.py        # Argument parsing
│   ├── display.py           # Rich formatting
│   └── models.py            # Data models
├── tests/
│   ├── __init__.py
│   ├── test_todo_manager.py
│   ├── test_cli_parser.py
│   ├── test_integration.py
│   └── conftest.py
├── docs/
│   └── commands.md
├── requirements.txt
├── setup.py
└── README.md
```

## Limitations (By Design - Phase I)
- **No persistence**: Todos are stored in memory only and lost when program exits
- **Single user**: No authentication or multi-user support
- **Local only**: No web interface or API

These limitations are intentional for Phase I. Future phases will add:
- Phase II: Web interface, database persistence, authentication
- Phase III: AI chatbot interface
- Phase IV: Kubernetes deployment
- Phase V: Cloud-native with advanced features

## Specifications
Full specifications available in:
- `../../specs/phases/phase1-console/01-todo-crud.md`
- `../../specs/phases/phase1-console/02-console-ui.md`
- `../../specs/phases/phase1-console/03-testing.md`

## Contributing
This is a hackathon project following spec-driven development principles.

## License
MIT License

## Phase I Submission
- **Deadline**: December 7, 2025
- **Demo Video**: 90 seconds maximum
- **Submission**: See docs/submission-checklist.md
