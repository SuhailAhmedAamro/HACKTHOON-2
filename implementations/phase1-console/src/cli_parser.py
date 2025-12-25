"""Command-line argument parser for the todo application."""

import argparse
import sys


def create_parser() -> argparse.ArgumentParser:
    """
    Create and configure the argument parser.

    Returns:
        Configured ArgumentParser instance
    """
    parser = argparse.ArgumentParser(
        prog="todo",
        description="A beautiful console todo application",
        epilog="Examples:\n"
               "  todo add \"Buy groceries\" --description \"Milk, eggs, bread\"\n"
               "  todo list\n"
               "  todo list --completed\n"
               "  todo view <id>\n"
               "  todo update <id> --title \"New title\"\n"
               "  todo complete <id>\n"
               "  todo delete <id>",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add command
    add_parser = subparsers.add_parser("add", help="Create a new todo")
    add_parser.add_argument("title", help="Todo title (max 200 characters)")
    add_parser.add_argument(
        "--description",
        "-d",
        default="",
        help="Todo description (optional, max 1000 characters)"
    )

    # List command
    list_parser = subparsers.add_parser("list", help="List all todos")
    list_group = list_parser.add_mutually_exclusive_group()
    list_group.add_argument(
        "--completed",
        action="store_true",
        help="Show only completed todos"
    )
    list_group.add_argument(
        "--pending",
        action="store_true",
        help="Show only pending todos"
    )

    # View command
    view_parser = subparsers.add_parser("view", help="View todo details")
    view_parser.add_argument("id", help="Todo ID (UUID or first 8 characters)")

    # Update command
    update_parser = subparsers.add_parser("update", help="Update a todo")
    update_parser.add_argument("id", help="Todo ID (UUID or first 8 characters)")
    update_parser.add_argument("--title", "-t", help="New title")
    update_parser.add_argument("--description", "-d", help="New description")

    # Complete command
    complete_parser = subparsers.add_parser("complete", help="Mark todo as completed")
    complete_parser.add_argument("id", help="Todo ID (UUID or first 8 characters)")

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a todo")
    delete_parser.add_argument("id", help="Todo ID (UUID or first 8 characters)")

    return parser


def parse_args(args=None):
    """
    Parse command-line arguments.

    Args:
        args: List of arguments (defaults to sys.argv[1:])

    Returns:
        Parsed arguments namespace
    """
    parser = create_parser()

    if args is None:
        args = sys.argv[1:]

    # Show help if no command provided
    if not args:
        parser.print_help()
        sys.exit(0)

    return parser.parse_args(args)
