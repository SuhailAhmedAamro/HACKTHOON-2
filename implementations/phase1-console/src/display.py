"""Display functions using Rich library for beautiful console output."""

from typing import List
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Confirm
from .models import Todo

# Configure console with safe encoding for Windows
console = Console(force_terminal=True, legacy_windows=False)


def print_success(message: str):
    """Print a success message in green with checkmark."""
    console.print(f"[green][SUCCESS][/green] {message}")


def print_error(message: str):
    """Print an error message in red with X mark."""
    console.print(f"[red][ERROR][/red] {message}")


def print_info(message: str):
    """Print an info message in blue."""
    console.print(message, style="blue")


def display_todos(todos: List[Todo]):
    """
    Display todos in a formatted table.

    Args:
        todos: List of Todo objects to display
    """
    if not todos:
        print_info("No todos found.")
        return

    table = Table(title="Todo List", show_header=True, header_style="bold magenta")
    table.add_column("ID", style="cyan", no_wrap=True)
    table.add_column("Title", style="white")
    table.add_column("Status", justify="center")
    table.add_column("Created", style="dim")

    for todo in todos:
        # Truncate ID to first 8 characters
        short_id = todo.id[:8]

        # Truncate long titles
        title = todo.title
        if len(title) > 50:
            title = title[:47] + "..."

        # Status with color
        if todo.completed:
            status = "[green]Completed[/green]"
        else:
            status = "[yellow]Pending[/yellow]"

        # Format created date
        created = todo.created_at.strftime("%Y-%m-%d %H:%M")

        table.add_row(short_id, title, status, created)

    console.print(table)

    # Summary
    total = len(todos)
    completed = sum(1 for t in todos if t.completed)
    pending = total - completed
    console.print(f"\nTotal: {total} todos ({pending} pending, {completed} completed)")


def display_todo_details(todo: Todo):
    """
    Display detailed view of a single todo.

    Args:
        todo: The Todo object to display
    """
    status = "[green]Completed[/green]" if todo.completed else "[yellow]Pending[/yellow]"

    content = f"""[bold]ID:[/bold]          {todo.id}
[bold]Title:[/bold]       {todo.title}
[bold]Description:[/bold] {todo.description or '(no description)'}
[bold]Status:[/bold]      {status}
[bold]Created:[/bold]     {todo.created_at.strftime("%Y-%m-%d %H:%M:%S")}
[bold]Updated:[/bold]     {todo.updated_at.strftime("%Y-%m-%d %H:%M:%S")}"""

    panel = Panel(
        content,
        title="[bold]TODO DETAILS[/bold]",
        border_style="blue",
        padding=(1, 2)
    )
    console.print(panel)


def confirm_delete() -> bool:
    """
    Ask user to confirm deletion.

    Returns:
        True if user confirms, False otherwise
    """
    return Confirm.ask("Are you sure you want to delete this todo?", default=False)
