# Phase II: Database Specification

## Overview
PostgreSQL database hosted on Neon with SQLModel ORM.

## Database Provider
**Neon**: Serverless Postgres
- Website: https://neon.tech
- Free tier: 3GB storage
- Auto-scaling
- Branching support

## Connection

### Environment Variables
```bash
DATABASE_URL="postgresql://user:pass@host/dbname?sslmode=require"
```

### SQLModel Configuration
```python
from sqlmodel import create_engine, Session

engine = create_engine(
    os.getenv("DATABASE_URL"),
    echo=True,  # Log SQL queries
    pool_pre_ping=True,  # Verify connections
)

def get_session():
    with Session(engine) as session:
        yield session
```

## Schema

### Users Table
```sql
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    name VARCHAR(100) NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_users_email ON users(email);
```

### Todos Table
```sql
CREATE TABLE todos (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    title VARCHAR(200) NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT FALSE,
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_todos_user_id ON todos(user_id);
CREATE INDEX idx_todos_completed ON todos(completed);
CREATE INDEX idx_todos_created_at ON todos(created_at DESC);
```

## SQLModel Models

### User Model
```python
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
import uuid

class User(SQLModel, table=True):
    __tablename__ = "users"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    email: str = Field(unique=True, index=True, max_length=255)
    name: str = Field(max_length=100)
    password_hash: str = Field(max_length=255)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    todos: list["Todo"] = Relationship(back_populates="user")
```

### Todo Model
```python
class Todo(SQLModel, table=True):
    __tablename__ = "todos"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    title: str = Field(max_length=200)
    description: str | None = Field(default=None)
    completed: bool = Field(default=False, index=True)
    user_id: uuid.UUID = Field(foreign_key="users.id", index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow, index=True)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    user: User = Relationship(back_populates="todos")
```

## Migrations

### Alembic Setup
```bash
pip install alembic
alembic init migrations
```

### Configuration
```python
# migrations/env.py
from sqlmodel import SQLModel
from app.models import User, Todo

target_metadata = SQLModel.metadata
```

### Create Migration
```bash
alembic revision --autogenerate -m "Create users and todos tables"
alembic upgrade head
```

## Database Operations

### Create
```python
def create_todo(session: Session, user_id: uuid.UUID, data: TodoCreate) -> Todo:
    todo = Todo(
        title=data.title,
        description=data.description,
        user_id=user_id
    )
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo
```

### Read
```python
def get_todos(
    session: Session,
    user_id: uuid.UUID,
    completed: bool | None = None,
    limit: int = 100,
    offset: int = 0
) -> list[Todo]:
    query = select(Todo).where(Todo.user_id == user_id)

    if completed is not None:
        query = query.where(Todo.completed == completed)

    query = query.order_by(Todo.created_at.desc()).offset(offset).limit(limit)

    return session.exec(query).all()
```

### Update
```python
def update_todo(
    session: Session,
    todo_id: uuid.UUID,
    user_id: uuid.UUID,
    data: TodoUpdate
) -> Todo:
    todo = session.get(Todo, todo_id)
    if not todo or todo.user_id != user_id:
        raise ValueError("Todo not found")

    for key, value in data.dict(exclude_unset=True).items():
        setattr(todo, key, value)

    todo.updated_at = datetime.utcnow()
    session.commit()
    session.refresh(todo)
    return todo
```

### Delete
```python
def delete_todo(session: Session, todo_id: uuid.UUID, user_id: uuid.UUID):
    todo = session.get(Todo, todo_id)
    if not todo or todo.user_id != user_id:
        raise ValueError("Todo not found")

    session.delete(todo)
    session.commit()
```

## Seed Data

### Development Seeds
```python
# database/seeds/dev_data.py
from sqlmodel import Session
from app.models import User, Todo
import bcrypt

def seed_dev_data(session: Session):
    # Create test user
    user = User(
        email="test@example.com",
        name="Test User",
        password_hash=bcrypt.hashpw("password123".encode(), bcrypt.gensalt())
    )
    session.add(user)
    session.commit()
    session.refresh(user)

    # Create sample todos
    todos = [
        Todo(title="Buy groceries", user_id=user.id),
        Todo(title="Finish homework", completed=True, user_id=user.id),
        Todo(title="Call mom", user_id=user.id),
    ]
    for todo in todos:
        session.add(todo)

    session.commit()
```

## Backup & Recovery
- Neon automatic backups (7 days retention)
- Manual backup: `pg_dump` command
- Point-in-time recovery support

## Performance Optimization
- Indexes on frequently queried columns
- Connection pooling
- Query optimization with `EXPLAIN ANALYZE`
- Pagination for large result sets

## Security
- SSL/TLS connections required
- Password hashing with bcrypt
- SQL injection prevention (parameterized queries)
- Row-level security (user can only access own todos)

## Monitoring
- Neon dashboard for metrics
- Query performance tracking
- Connection pool monitoring
- Slow query logging

## Success Criteria
- Database schema created
- Models defined with SQLModel
- Migrations working
- CRUD operations functional
- Indexes in place
- Seed data for development
- Connection pooling configured
