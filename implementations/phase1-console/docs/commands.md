# Todo Console Commands Reference

## Overview
Complete command reference for the console todo application.

## Commands

### Add a Todo
Create a new todo item.

```bash
python -m src.main add "Title" [--description "Description"]
python -m src.main add "Title" [-d "Description"]
```

**Arguments:**
- `title` (required): Todo title (max 200 characters)
- `--description`, `-d` (optional): Todo description (max 1000 characters)

**Examples:**
```bash
python -m src.main add "Buy groceries"
python -m src.main add "Buy groceries" --description "Milk, eggs, bread"
python -m src.main add "Finish homework" -d "Math and Science chapters"
```

---

### List Todos
Display all todos in a table format.

```bash
python -m src.main list [--completed|--pending]
```

**Options:**
- No flags: Show all todos
- `--completed`: Show only completed todos
- `--pending`: Show only pending todos

**Examples:**
```bash
python -m src.main list
python -m src.main list --completed
python -m src.main list --pending
```

**Output:**
- Table with ID (first 8 chars), Title, Status, Created date
- Summary: Total count, pending count, completed count
- Sorted by creation date (newest first)
- Status colored: Green for completed, Yellow for pending

---

### View Todo Details
Display full details of a specific todo.

```bash
python -m src.main view <id>
```

**Arguments:**
- `id` (required): Todo ID (full UUID or first 8 characters)

**Examples:**
```bash
python -m src.main view a1b2c3d4
python -m src.main view a1b2c3d4-e5f6-7g8h-9i0j-k1l2m3n4o5p6
```

**Output:**
- Detailed panel showing all fields:
  - ID (full UUID)
  - Title
  - Description
  - Status
  - Created timestamp
  - Updated timestamp

---

### Update a Todo
Update a todo's title and/or description.

```bash
python -m src.main update <id> [--title "New title"] [--description "New description"]
python -m src.main update <id> [-t "New title"] [-d "New description"]
```

**Arguments:**
- `id` (required): Todo ID (full UUID or first 8 characters)
- `--title`, `-t` (optional): New title
- `--description`, `-d` (optional): New description

**Examples:**
```bash
python -m src.main update a1b2c3d4 --title "Buy groceries and cook"
python -m src.main update a1b2c3d4 -d "Updated description"
python -m src.main update a1b2c3d4 -t "New title" -d "New description"
```

**Notes:**
- At least one of `--title` or `--description` must be provided
- Updates the `updated_at` timestamp automatically
- Preserves other fields (completed status, created date, etc.)

---

### Complete a Todo
Mark a todo as completed.

```bash
python -m src.main complete <id>
```

**Arguments:**
- `id` (required): Todo ID (full UUID or first 8 characters)

**Examples:**
```bash
python -m src.main complete a1b2c3d4
```

**Notes:**
- Sets `completed` to `true`
- Updates the `updated_at` timestamp
- Can be run multiple times on the same todo (idempotent)

---

### Delete a Todo
Delete a todo permanently.

```bash
python -m src.main delete <id>
```

**Arguments:**
- `id` (required): Todo ID (full UUID or first 8 characters)

**Examples:**
```bash
python -m src.main delete a1b2c3d4
```

**Notes:**
- Shows todo details before deletion
- Asks for confirmation (y/N)
- Cannot be undone (in-memory storage is lost on exit anyway)

---

### Help
Display help information.

```bash
python -m src.main --help
python -m src.main <command> --help
```

**Examples:**
```bash
python -m src.main --help
python -m src.main add --help
python -m src.main list --help
```

---

## Complete Workflow Example

```bash
# Create todos
python -m src.main add "Buy groceries" -d "Milk, eggs, bread"
python -m src.main add "Finish homework" -d "Math and Science"
python -m src.main add "Call dentist"

# List all todos
python -m src.main list

# View details of a specific todo
python -m src.main view a1b2c3d4

# Update a todo
python -m src.main update a1b2c3d4 -t "Buy groceries and cook dinner"

# Complete a todo
python -m src.main complete a1b2c3d4

# List only pending todos
python -m src.main list --pending

# Delete a todo
python -m src.main delete e5f6g7h8

# List completed todos
python -m src.main list --completed
```

---

## Error Handling

The application provides clear error messages for common issues:

### Title Required
```bash
python -m src.main add ""
# ✗ Error: Title is required
```

### Title Too Long
```bash
python -m src.main add "Very long title that exceeds 200 characters..."
# ✗ Error: Title cannot exceed 200 characters
```

### Todo Not Found
```bash
python -m src.main view invalid-id
# ✗ Error: Todo not found (ID: invalid-id)
```

### Update Without Changes
```bash
python -m src.main update a1b2c3d4
# ✗ Error: Please provide --title and/or --description to update
```

---

## Tips

1. **Short IDs**: You can use just the first 8 characters of the UUID for most commands
2. **Tab Completion**: Install the package with `pip install -e .` to get the `todo` command
3. **Quotes**: Use quotes around titles and descriptions with spaces
4. **Help**: Use `--help` on any command to see detailed usage
5. **Colors**: The output is color-coded for better readability

---

## Technical Notes

- **Storage**: All data is stored in memory and lost when the program exits
- **IDs**: UUIDs are automatically generated for each todo
- **Timestamps**: Created and updated timestamps are maintained automatically
- **Sorting**: Todos are always sorted by creation date (newest first)
- **Validation**: Input is validated before processing to prevent errors
