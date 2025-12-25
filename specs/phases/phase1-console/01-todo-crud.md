# Phase I: Todo CRUD Operations

## Overview
Implement core todo management functionality in a Python console application with in-memory storage.

## Requirements

### Create Todo
```bash
python todo.py add "Buy groceries" --description "Milk, eggs, bread"
```
- Generate unique ID (UUID4)
- Store title (required, max 200 chars)
- Store description (optional, max 1000 chars)
- Set completed = false
- Record createdAt and updatedAt timestamps
- Display success message with todo ID

### List Todos
```bash
python todo.py list
python todo.py list --completed
python todo.py list --pending
```
- Display all todos in table format
- Show ID, title, status, created date
- Support filtering by completion status
- Sort by creation date (newest first)
- Display count summary

### View Todo
```bash
python todo.py view <todo-id>
```
- Display full todo details
- Show all fields including description
- Format timestamps in readable format
- Handle invalid ID gracefully

### Update Todo
```bash
python todo.py update <todo-id> --title "New title" --description "New description"
```
- Allow updating title and/or description
- Update updatedAt timestamp
- Preserve other fields
- Display updated todo

### Complete Todo
```bash
python todo.py complete <todo-id>
```
- Mark todo as completed
- Update updatedAt timestamp
- Display confirmation

### Delete Todo
```bash
python todo.py delete <todo-id>
```
- Remove todo from storage
- Ask for confirmation
- Display success message
- Handle invalid ID

## Data Structure
```python
@dataclass
class Todo:
    id: str
    title: str
    description: str
    completed: bool
    created_at: datetime
    updated_at: datetime
```

## Storage
- In-memory list: `todos: List[Todo] = []`
- No persistence between runs
- Data lost on program exit

## Validation
- Title: Required, 1-200 characters
- Description: Optional, max 1000 characters
- ID: Must be valid UUID
- Operations fail gracefully with error messages

## Success Criteria
- All CRUD operations work correctly
- Input validation prevents invalid data
- Error messages are clear and helpful
- Table formatting is clean and readable
