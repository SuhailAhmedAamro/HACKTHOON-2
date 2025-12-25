# Phase I: Console Todo App - Claude Code Instructions

## Project Context
This is Phase I of the Hackathon II todo application. You are implementing a Python command-line todo application with in-memory storage.

## Implementation Path
**Current directory**: `implementations/phase1-console/`

## Specifications
All specifications for this phase are located in:
- `../../specs/phases/phase1-console/01-todo-crud.md` - Core CRUD operations
- `../../specs/phases/phase1-console/02-console-ui.md` - CLI UI with Rich library
- `../../specs/phases/phase1-console/03-testing.md` - Testing requirements

**CRITICAL**: Read ALL specification files before implementing ANY code.

## Technology Stack
- **Language**: Python 3.11+
- **CLI Framework**: argparse (built-in)
- **UI Library**: Rich (for formatting and tables)
- **Testing**: pytest, pytest-cov
- **Storage**: In-memory list (no persistence)

## Project Structure
```
phase1-console/
├── src/
│   ├── __init__.py
│   ├── main.py              # CLI entry point
│   ├── todo_manager.py      # Business logic
│   ├── cli_parser.py        # Argument parsing
│   ├── display.py           # Rich formatting
│   └── models.py            # Data classes
├── tests/
│   ├── __init__.py
│   ├── test_todo_manager.py
│   ├── test_cli_parser.py
│   ├── test_integration.py
│   └── conftest.py
├── docs/
│   ├── commands.md
│   ├── demo-script.md
│   └── submission-checklist.md
├── requirements.txt
├── setup.py
├── README.md
└── CLAUDE.md (this file)
```

## Implementation Guidelines

### Step 1: Read Specifications
```bash
# Read all phase specs FIRST
cat ../../specs/phases/phase1-console/01-todo-crud.md
cat ../../specs/phases/phase1-console/02-console-ui.md
cat ../../specs/phases/phase1-console/03-testing.md
```

### Step 2: Set Up Dependencies
```python
# requirements.txt
rich>=13.0.0
pytest>=7.0.0
pytest-cov>=4.0.0
freezegun>=1.2.0
```

### Step 3: Implement Core Models
Start with `src/models.py`:
```python
from dataclasses import dataclass, field
from datetime import datetime
import uuid

@dataclass
class Todo:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    title: str = ""
    description: str = ""
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
```

### Step 4: Implement Business Logic
Implement `src/todo_manager.py` with:
- `create(title, description) -> Todo`
- `list(completed=None) -> List[Todo]`
- `get(todo_id) -> Todo`
- `update(todo_id, title=None, description=None) -> Todo`
- `complete(todo_id) -> Todo`
- `delete(todo_id) -> bool`

### Step 5: Create CLI Parser
Implement `src/cli_parser.py` with argparse for all commands:
- `add <title> [--description DESC]`
- `list [--completed|--pending]`
- `view <id>`
- `update <id> [--title TITLE] [--description DESC]`
- `complete <id>`
- `delete <id>`

### Step 6: Build Rich UI
Implement `src/display.py` for:
- Table formatting with Rich
- Success/error messages
- Detail view boxes
- Color coding

### Step 7: Create Main Entry Point
Implement `src/main.py` that:
- Parses CLI arguments
- Calls TodoManager methods
- Displays results using display functions
- Handles errors gracefully

### Step 8: Write Tests
Follow testing spec to create:
- Unit tests for TodoManager
- Unit tests for CLI parser
- Integration tests for full workflows
- Achieve 80%+ code coverage

### Step 9: Create Documentation
- README.md with installation and usage
- docs/commands.md with all CLI commands
- docs/demo-script.md for 90-second video
- docs/submission-checklist.md

## Critical Requirements

### Data Validation
- Title: Required, 1-200 characters
- Description: Optional, max 1000 characters
- ID: Must be valid UUID

### Error Handling
- Clear error messages for all failures
- Graceful handling of invalid IDs
- Validation before operations
- No crashes on bad input

### UI Quality
- Use Rich tables for list view
- Color-code completion status (Green=completed, Yellow=pending)
- Show success messages with checkmark
- Show error messages in red
- Include help text

### Testing
- Minimum 80% code coverage
- All CRUD operations tested
- Edge cases covered
- Integration tests for workflows

## Commands to Run

### Installation
```bash
pip install -r requirements.txt
```

### Running the App
```bash
python -m src.main add "Buy groceries"
python -m src.main list
python -m src.main complete <id>
```

### Running Tests
```bash
pytest
pytest --cov=src --cov-report=html
pytest -v
```

## What NOT to Implement
- Database or file persistence (in-memory only!)
- Authentication (not required for Phase I)
- Web interface (that's Phase II)
- Advanced features like priorities, tags (that's Phase V)

## Success Criteria
- [ ] All CRUD operations work
- [ ] CLI interface is user-friendly
- [ ] Rich formatting looks professional
- [ ] All tests pass with 80%+ coverage
- [ ] Error handling is robust
- [ ] README is complete
- [ ] Demo video script ready
- [ ] Code is clean and well-documented

## Submission Checklist
Before submitting Phase I, ensure:
1. All specs are implemented
2. Tests pass and coverage is 80%+
3. Documentation is complete
4. Code follows Python best practices
5. Demo video script is ready
6. No crashes or unhandled exceptions

## Tips for Claude Code Users
- Read specs BEFORE writing code
- Implement incrementally (models → logic → CLI → UI → tests)
- Test each component before moving on
- Use Rich library examples from the docs
- Follow Python naming conventions (PEP 8)
- Add type hints for clarity
- Write docstrings for all functions

## Links
- Rich Documentation: https://rich.readthedocs.io/
- Python argparse: https://docs.python.org/3/library/argparse.html
- pytest Documentation: https://docs.pytest.org/

## Need Help?
If Claude Code encounters issues:
1. Review the specification files
2. Check implementation examples in specs
3. Verify all requirements are met
4. Test incrementally
5. Review error messages carefully

Remember: This is Phase I. Keep it simple. Focus on core functionality and clean code.
