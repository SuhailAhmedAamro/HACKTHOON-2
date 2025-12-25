"""Demo script to showcase all features of the todo application."""

from src.todo_manager import TodoManager
from src.display import (
    display_todos,
    display_todo_details,
    print_success,
    print_error,
    print_info
)

def main():
    print_info("=== Phase I: Console Todo App Demo ===\n")

    manager = TodoManager()

    # Create todos
    print_info("Creating todos...")
    todo1 = manager.create("Buy groceries", "Milk, eggs, bread")
    print_success(f"Created: '{todo1.title}' (ID: {todo1.id[:8]})")

    todo2 = manager.create("Finish homework", "Math and Science")
    print_success(f"Created: '{todo2.title}' (ID: {todo2.id[:8]})")

    todo3 = manager.create("Call dentist", "Schedule appointment")
    print_success(f"Created: '{todo3.title}' (ID: {todo3.id[:8]})\n")

    # List all todos
    print_info("All todos:")
    display_todos(manager.list())
    print()

    # Complete a todo
    print_info(f"Completing '{todo1.title}'...")
    manager.complete(todo1.id)
    print_success("Todo marked as completed!\n")

    # View details
    print_info("Todo details:")
    display_todo_details(todo1)
    print()

    # Update a todo
    print_info(f"Updating '{todo2.title}'...")
    manager.update(todo2.id, title="Finish homework and study for test")
    print_success("Todo updated!\n")

    # List pending todos
    print_info("Pending todos:")
    display_todos(manager.list(completed=False))
    print()

    # List completed todos
    print_info("Completed todos:")
    display_todos(manager.list(completed=True))
    print()

    # Delete a todo
    print_info(f"Deleting '{todo3.title}'...")
    manager.delete(todo3.id)
    print_success("Todo deleted!\n")

    # Final list
    print_info("Final todo list:")
    display_todos(manager.list())
    print()

    # Error handling demo
    print_info("Testing error handling:")
    try:
        manager.create("")
    except ValueError as e:
        print_error(str(e))

    try:
        manager.get("invalid-id")
    except ValueError as e:
        print_error(str(e))

    print()
    print_info("=== Demo Complete! ===")
    print_info(f"Total todos remaining: {len(manager.list())}")
    print_success("All features working perfectly!")


if __name__ == "__main__":
    main()
