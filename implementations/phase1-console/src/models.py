"""Data models for the todo application."""

from dataclasses import dataclass, field
from datetime import datetime
import uuid


@dataclass
class Todo:
    """Todo item with all required fields."""

    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    title: str = ""
    description: str = ""
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)

    def __post_init__(self):
        """Validate todo data after initialization."""
        if self.title and len(self.title) > 200:
            raise ValueError("Title cannot exceed 200 characters")
        if self.description and len(self.description) > 1000:
            raise ValueError("Description cannot exceed 1000 characters")
