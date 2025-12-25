"""Main entry point for the todo console application."""

import sys
from .cli_parser import parse_args
from .todo_manager import TodoManager
from .display import (
    display_todos,
    display_todo_details,
    print_success,
    print_error,
    confirm_delete
)

# Global todo manager (in-memory storage)
manager = TodoManager()


def find_todo_by_partial_id(partial_id: str) -> str:
    """
    Find a todo by partial ID (first 8 characters or full UUID).

    Args:
        partial_id: Partial or full UUID

    Returns:
        Full UUID

    Raises:
        ValueError: If no match or multiple matches found
    """
    matches = [t for t in manager.todos if t.id.startswith(partial_id)]

    if len(matches) == 0:
        raise ValueError(f"Todo not found (ID: {partial_id})")
    elif len(matches) > 1:
        raise ValueError(f"Ambiguous ID: {partial_id} matches multiple todos")

    return matches[0].id


def handle_add(args):
    """Handle the add command."""
    try:
        todo = manager.create(args.title, args.description)
        print_success(f"Todo created successfully! (ID: {todo.id[:8]})")
    except ValueError as e:
        print_error(str(e))
        sys.exit(1)


def handle_list(args):
    """Handle the list command."""
    try:
        if args.completed:
            todos = manager.list(completed=True)
        elif args.pending:
            todos = manager.list(completed=False)
        else:
            todos = manager.list()

        display_todos(todos)
    except Exception as e:
        print_error(str(e))
        sys.exit(1)


def handle_view(args):
    """Handle the view command."""
    try:
        todo_id = find_todo_by_partial_id(args.id)
        todo = manager.get(todo_id)
        display_todo_details(todo)
    except ValueError as e:
        print_error(str(e))
        sys.exit(1)


def handle_update(args):
    """Handle the update command."""
    try:
        todo_id = find_todo_by_partial_id(args.id)

        if args.title is None and args.description is None:
            print_error("Please provide --title and/or --description to update")
            sys.exit(1)

        manager.update(todo_id, title=args.title, description=args.description)
        print_success("Todo updated successfully!")

    except ValueError as e:
        print_error(str(e))
        sys.exit(1)


def handle_complete(args):
    """Handle the complete command."""
    try:
        todo_id = find_todo_by_partial_id(args.id)
        manager.complete(todo_id)
        print_success("Todo marked as completed!")
    except ValueError as e:
        print_error(str(e))
        sys.exit(1)


def handle_delete(args):
    """Handle the delete command."""
    try:
        todo_id = find_todo_by_partial_id(args.id)

        # Show todo details before deleting
        todo = manager.get(todo_id)
        display_todo_details(todo)

        # Confirm deletion
        if not confirm_delete():
            print_error("Deletion cancelled")
            sys.exit(0)

        manager.delete(todo_id)
        print_success("Todo deleted successfully!")

    except ValueError as e:
        print_error(str(e))
        sys.exit(1)


def main():
    """Main application entry point."""
    args = parse_args()

    if args.command == "add":
        handle_add(args)
    elif args.command == "list":
        handle_list(args)
    elif args.command == "view":
        handle_view(args)
    elif args.command == "update":
        handle_update(args)
    elif args.command == "complete":
        handle_complete(args)
    elif args.command == "delete":
        handle_delete(args)
    else:
        print_error("Invalid command. Use --help for usage.")
        sys.exit(1)


if __name__ == "__main__":
    main()
