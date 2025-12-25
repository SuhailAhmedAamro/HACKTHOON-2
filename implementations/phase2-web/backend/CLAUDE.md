# Phase II: Backend - Claude Code Instructions

## Project Context
This is the FastAPI backend for Phase II of the Hackathon Todo application.

## Implementation Path
**Current directory**: `implementations/phase2-web/backend/`

## Specifications
Read these specs BEFORE implementing:
- `../../../specs/phases/phase2-web/01-authentication.md`
- `../../../specs/phases/phase2-web/02-rest-api.md`
- `../../../specs/phases/phase2-web/04-database.md`

## Technology Stack
- FastAPI
- SQLModel (ORM)
- Pydantic (validation)
- Python 3.11+
- JWT tokens (python-jose)
- bcrypt (password hashing)
- Alembic (migrations)
- Neon PostgreSQL

## Implementation Steps

### 1. Setup
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install fastapi uvicorn sqlmodel python-jose[cryptography] passlib[bcrypt] python-multipart alembic psycopg2-binary
```

### 2. Project Structure
```
backend/
├── routes/
│   ├── __init__.py
│   ├── auth.py           # Auth endpoints
│   └── todos.py          # Todo endpoints
├── auth/
│   ├── __init__.py
│   ├── jwt.py            # JWT utilities
│   └── password.py       # Password hashing
├── models.py             # Database models
├── database.py           # DB connection
├── schemas.py            # Pydantic schemas
├── dependencies.py       # FastAPI dependencies
├── config.py             # Configuration
├── main.py               # FastAPI app
└── requirements.txt
```

### 3. Database Models (models.py)
```python
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
import uuid

class User(SQLModel, table=True):
    __tablename__ = "users"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    email: str = Field(unique=True, index=True)
    name: str
    password_hash: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    todos: list["Todo"] = Relationship(back_populates="user")

class Todo(SQLModel, table=True):
    __tablename__ = "todos"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    title: str = Field(max_length=200)
    description: str | None = None
    completed: bool = Field(default=False)
    user_id: uuid.UUID = Field(foreign_key="users.id")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    user: User = Relationship(back_populates="todos")
```

### 4. Database Connection (database.py)
```python
from sqlmodel import create_engine, Session
import os

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(
    DATABASE_URL,
    echo=True,
    pool_pre_ping=True,
)

def get_session():
    with Session(engine) as session:
        yield session
```

### 5. JWT Authentication (auth/jwt.py)
```python
from jose import jwt
from datetime import datetime, timedelta
import os

SECRET_KEY = os.getenv("JWT_SECRET")
ALGORITHM = "HS256"
EXPIRATION = 3600  # 1 hour

def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(seconds=EXPIRATION)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def verify_token(token: str) -> dict:
    payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    return payload
```

### 6. Password Hashing (auth/password.py)
```python
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)
```

### 7. FastAPI Application (main.py)
```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import auth, todos
import os

app = FastAPI(title="Todo API", version="2.0.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("CORS_ORIGINS", "http://localhost:3000").split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(todos.router, prefix="/api/todos", tags=["todos"])

@app.get("/health")
def health():
    return {"status": "ok"}
```

### 8. Auth Routes (routes/auth.py)
```python
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from database import get_session
from models import User
from schemas import UserRegister, UserLogin, Token
from auth.jwt import create_access_token
from auth.password import hash_password, verify_password

router = APIRouter()

@router.post("/register")
def register(data: UserRegister, session: Session = Depends(get_session)):
    # Check if user exists
    existing = session.exec(
        select(User).where(User.email == data.email)
    ).first()

    if existing:
        raise HTTPException(409, "Email already registered")

    # Create user
    user = User(
        email=data.email,
        name=data.name,
        password_hash=hash_password(data.password)
    )
    session.add(user)
    session.commit()
    session.refresh(user)

    return {"id": user.id, "email": user.email, "name": user.name}

@router.post("/login")
def login(data: UserLogin, session: Session = Depends(get_session)):
    user = session.exec(
        select(User).where(User.email == data.email)
    ).first()

    if not user or not verify_password(data.password, user.password_hash):
        raise HTTPException(401, "Invalid credentials")

    token = create_access_token({"sub": str(user.id), "email": user.email})

    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "email": user.email,
            "name": user.name
        }
    }
```

### 9. Todo Routes (routes/todos.py)
```python
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from database import get_session
from models import Todo
from schemas import TodoCreate, TodoUpdate
from dependencies import get_current_user
import uuid

router = APIRouter()

@router.post("/")
def create_todo(
    data: TodoCreate,
    user_id: uuid.UUID = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    todo = Todo(**data.dict(), user_id=user_id)
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo

@router.get("/")
def list_todos(
    completed: bool | None = None,
    user_id: uuid.UUID = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    query = select(Todo).where(Todo.user_id == user_id)

    if completed is not None:
        query = query.where(Todo.completed == completed)

    todos = session.exec(query.order_by(Todo.created_at.desc())).all()
    return {"todos": todos, "total": len(todos)}

@router.get("/{todo_id}")
def get_todo(
    todo_id: uuid.UUID,
    user_id: uuid.UUID = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    todo = session.get(Todo, todo_id)
    if not todo or todo.user_id != user_id:
        raise HTTPException(404, "Todo not found")
    return todo

@router.put("/{todo_id}")
def update_todo(
    todo_id: uuid.UUID,
    data: TodoUpdate,
    user_id: uuid.UUID = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    todo = session.get(Todo, todo_id)
    if not todo or todo.user_id != user_id:
        raise HTTPException(404, "Todo not found")

    for key, value in data.dict(exclude_unset=True).items():
        setattr(todo, key, value)

    todo.updated_at = datetime.utcnow()
    session.commit()
    session.refresh(todo)
    return todo

@router.delete("/{todo_id}")
def delete_todo(
    todo_id: uuid.UUID,
    user_id: uuid.UUID = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    todo = session.get(Todo, todo_id)
    if not todo or todo.user_id != user_id:
        raise HTTPException(404, "Todo not found")

    session.delete(todo)
    session.commit()
    return {"success": True}
```

### 10. Dependencies (dependencies.py)
```python
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthCredentials
from auth.jwt import verify_token
from jose import JWTError
import uuid

security = HTTPBearer()

def get_current_user(credentials: HTTPAuthCredentials = Depends(security)) -> uuid.UUID:
    try:
        payload = verify_token(credentials.credentials)
        user_id = payload.get("sub")
        if not user_id:
            raise HTTPException(401, "Invalid token")
        return uuid.UUID(user_id)
    except JWTError:
        raise HTTPException(401, "Invalid token")
```

## Environment Variables (.env)
```bash
DATABASE_URL=postgresql://user:pass@host/db?sslmode=require
JWT_SECRET=your-secret-key-change-this
JWT_ALGORITHM=HS256
JWT_EXPIRATION=3600
CORS_ORIGINS=http://localhost:3000
```

## Database Migrations

### Setup Alembic
```bash
alembic init migrations
```

### Configure (migrations/env.py)
```python
from models import SQLModel
target_metadata = SQLModel.metadata
```

### Create Migration
```bash
alembic revision --autogenerate -m "Create users and todos tables"
```

### Apply
```bash
alembic upgrade head
```

## Running
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## Testing
```bash
pytest
pytest --cov=. --cov-report=html
```

## Success Criteria
- [ ] All endpoints working
- [ ] Authentication functional
- [ ] JWT tokens validated
- [ ] Database models created
- [ ] Migrations applied
- [ ] CORS configured
- [ ] API docs at /docs
- [ ] Tests passing

## Security Checklist
- [ ] Passwords hashed with bcrypt
- [ ] JWT secret in environment
- [ ] SQL injection prevented (SQLModel)
- [ ] CORS properly configured
- [ ] Input validation with Pydantic
- [ ] User can only access own todos
