# Phase II: REST API Specification

## Overview
FastAPI backend with complete CRUD operations for todos.

## Base URL
```
Development: http://localhost:8000
Production: https://api.yourdomain.com
```

## Authentication
All endpoints require JWT token except health check:
```
Authorization: Bearer <token>
```

## Endpoints

### Health Check
```
GET /health
```
Response:
```json
{
  "status": "ok",
  "timestamp": "2025-12-25T10:00:00Z"
}
```

### Create Todo
```
POST /api/todos
```
Request:
```json
{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread"
}
```
Response (201):
```json
{
  "id": "uuid",
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": false,
  "userId": "uuid",
  "createdAt": "2025-12-25T10:00:00Z",
  "updatedAt": "2025-12-25T10:00:00Z"
}
```

### List Todos
```
GET /api/todos?completed=false&limit=10&offset=0
```
Query Parameters:
- `completed` (optional): Filter by status
- `limit` (optional, default 100): Items per page
- `offset` (optional, default 0): Pagination offset

Response (200):
```json
{
  "todos": [...],
  "total": 42,
  "limit": 10,
  "offset": 0
}
```

### Get Todo
```
GET /api/todos/{todo_id}
```
Response (200):
```json
{
  "id": "uuid",
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": false,
  "userId": "uuid",
  "createdAt": "2025-12-25T10:00:00Z",
  "updatedAt": "2025-12-25T10:00:00Z"
}
```

### Update Todo
```
PUT /api/todos/{todo_id}
```
Request:
```json
{
  "title": "Buy groceries and cook",
  "description": "Updated description"
}
```
Response (200): Updated todo object

### Partial Update
```
PATCH /api/todos/{todo_id}
```
Request (any fields):
```json
{
  "completed": true
}
```
Response (200): Updated todo object

### Complete Todo
```
PATCH /api/todos/{todo_id}/complete
```
Response (200): Updated todo with completed=true

### Delete Todo
```
DELETE /api/todos/{todo_id}
```
Response (204): No content

## Data Models

### Todo Model
```python
from sqlmodel import SQLModel, Field
from datetime import datetime
import uuid

class Todo(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    title: str = Field(max_length=200)
    description: str | None = Field(default=None, max_length=1000)
    completed: bool = Field(default=False)
    user_id: uuid.UUID = Field(foreign_key="user.id")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
```

### Request/Response Schemas
```python
class TodoCreate(SQLModel):
    title: str = Field(min_length=1, max_length=200)
    description: str | None = Field(default=None, max_length=1000)

class TodoUpdate(SQLModel):
    title: str | None = Field(None, max_length=200)
    description: str | None = Field(None, max_length=1000)
    completed: bool | None = None

class TodoResponse(SQLModel):
    id: uuid.UUID
    title: str
    description: str | None
    completed: bool
    user_id: uuid.UUID
    created_at: datetime
    updated_at: datetime
```

## Error Responses

### 400 Bad Request
```json
{
  "detail": "Title is required"
}
```

### 401 Unauthorized
```json
{
  "detail": "Not authenticated"
}
```

### 403 Forbidden
```json
{
  "detail": "Not authorized to access this todo"
}
```

### 404 Not Found
```json
{
  "detail": "Todo not found"
}
```

### 422 Validation Error
```json
{
  "detail": [
    {
      "loc": ["body", "title"],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

## Validation Rules
- Title: Required, 1-200 characters
- Description: Optional, max 1000 characters
- User can only access their own todos
- Auto-update `updated_at` on any modification

## CORS Configuration
```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

## Rate Limiting
- 100 requests per minute per user
- 1000 requests per hour per user

## API Documentation
- Swagger UI: `/docs`
- ReDoc: `/redoc`
- OpenAPI JSON: `/openapi.json`

## Success Criteria
- All endpoints work correctly
- Proper error handling
- Input validation
- Authentication/authorization enforced
- API documentation generated
- CORS configured
- Rate limiting active
