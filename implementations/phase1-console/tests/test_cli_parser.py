"""Tests for CLI argument parser."""

import pytest
from src.cli_parser import parse_args, create_parser


def test_parse_add_command():
    """Test parsing add command."""
    args = parse_args(["add", "Buy milk"])
    assert args.command == "add"
    assert args.title == "Buy milk"
    assert args.description == ""


def test_parse_add_command_with_description():
    """Test parsing add command with description."""
    args = parse_args(["add", "Buy milk", "--description", "Whole milk"])
    assert args.command == "add"
    assert args.title == "Buy milk"
    assert args.description == "Whole milk"


def test_parse_add_command_with_description_short():
    """Test parsing add command with short description flag."""
    args = parse_args(["add", "Buy milk", "-d", "Whole milk"])
    assert args.command == "add"
    assert args.title == "Buy milk"
    assert args.description == "Whole milk"


def test_parse_list_command():
    """Test parsing list command."""
    args = parse_args(["list"])
    assert args.command == "list"
    assert args.completed is False
    assert args.pending is False


def test_parse_list_command_completed():
    """Test parsing list command with --completed."""
    args = parse_args(["list", "--completed"])
    assert args.command == "list"
    assert args.completed is True
    assert args.pending is False


def test_parse_list_command_pending():
    """Test parsing list command with --pending."""
    args = parse_args(["list", "--pending"])
    assert args.command == "list"
    assert args.completed is False
    assert args.pending is True


def test_parse_view_command():
    """Test parsing view command."""
    args = parse_args(["view", "abc123"])
    assert args.command == "view"
    assert args.id == "abc123"


def test_parse_update_command_title():
    """Test parsing update command with title."""
    args = parse_args(["update", "abc123", "--title", "New title"])
    assert args.command == "update"
    assert args.id == "abc123"
    assert args.title == "New title"
    assert args.description is None


def test_parse_update_command_description():
    """Test parsing update command with description."""
    args = parse_args(["update", "abc123", "--description", "New desc"])
    assert args.command == "update"
    assert args.id == "abc123"
    assert args.title is None
    assert args.description == "New desc"


def test_parse_update_command_both():
    """Test parsing update command with both title and description."""
    args = parse_args(["update", "abc123", "-t", "New title", "-d", "New desc"])
    assert args.command == "update"
    assert args.id == "abc123"
    assert args.title == "New title"
    assert args.description == "New desc"


def test_parse_complete_command():
    """Test parsing complete command."""
    args = parse_args(["complete", "abc123"])
    assert args.command == "complete"
    assert args.id == "abc123"


def test_parse_delete_command():
    """Test parsing delete command."""
    args = parse_args(["delete", "abc123"])
    assert args.command == "delete"
    assert args.id == "abc123"


def test_parse_invalid_command():
    """Test parsing invalid command fails."""
    with pytest.raises(SystemExit):
        parse_args(["invalid"])


def test_parse_no_args():
    """Test parsing with no arguments exits gracefully."""
    with pytest.raises(SystemExit):
        parse_args([])


def test_parser_help():
    """Test that parser has help text."""
    parser = create_parser()
    assert parser.description is not None
    assert parser.epilog is not None
