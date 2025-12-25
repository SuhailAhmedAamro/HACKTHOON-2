# Phase I: Console UI Design

## Overview
Create a beautiful, user-friendly command-line interface using Python Rich library.

## Library
- **Rich**: https://rich.readthedocs.io/
- Provides tables, colors, formatting, progress bars

## Table Display

### List View
```
┌──────────────────────────────────────┬──────────────────┬───────────┬─────────────────┐
│ ID                                   │ Title            │ Status    │ Created         │
├──────────────────────────────────────┼──────────────────┼───────────┼─────────────────┤
│ a1b2c3d4-...                        │ Buy groceries    │ Pending   │ 2025-12-25 10:00│
│ e5f6g7h8-...                        │ Finish homework  │ Completed │ 2025-12-24 15:30│
└──────────────────────────────────────┴──────────────────┴───────────┴─────────────────┘

Total: 2 todos (1 pending, 1 completed)
```

### Features
- Colored status: Green for completed, Yellow for pending
- Truncate long titles with ellipsis
- Show abbreviated ID (first 8 chars)
- Include row count summary

## Detail View
```
╔═══════════════════════════════════════════════════════════╗
║                      TODO DETAILS                         ║
╠═══════════════════════════════════════════════════════════╣
║ ID:          a1b2c3d4-e5f6-7g8h-9i0j-k1l2m3n4o5p6        ║
║ Title:       Buy groceries                                ║
║ Description: Milk, eggs, bread, cheese                    ║
║ Status:      Pending                                      ║
║ Created:     2025-12-25 10:00:00                         ║
║ Updated:     2025-12-25 10:00:00                         ║
╚═══════════════════════════════════════════════════════════╝
```

## Success Messages
```
✓ Todo created successfully! (ID: a1b2c3d4)
✓ Todo updated successfully!
✓ Todo marked as completed!
✓ Todo deleted successfully!
```

## Error Messages
```
✗ Error: Todo not found (ID: xyz123)
✗ Error: Title is required
✗ Error: Title too long (max 200 characters)
✗ Error: Invalid command. Use --help for usage.
```

## Help Text
```bash
python todo.py --help
```
Display comprehensive help with:
- Command list
- Usage examples
- Argument descriptions
- Tips and shortcuts

## Color Scheme
- **Success**: Green ([green])
- **Error**: Red ([red])
- **Warning**: Yellow ([yellow])
- **Info**: Blue ([blue])
- **Completed**: Green ([green])
- **Pending**: Yellow ([yellow])

## Prompts
- Confirmation before delete: "Are you sure? (y/N): "
- Use rich.prompt for interactive input

## Progress Indication
For future bulk operations:
```python
from rich.progress import track
for todo in track(todos, description="Processing..."):
    # process
```

## Requirements
- Install: `pip install rich`
- Import: `from rich.console import Console`
- Import: `from rich.table import Table`
