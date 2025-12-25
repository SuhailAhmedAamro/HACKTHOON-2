# System Architecture

## Evolution Across Phases

### Phase I: Console App
```
┌─────────────────────────┐
│   CLI Interface         │
│   (Rich formatting)     │
└───────────┬─────────────┘
            │
┌───────────▼─────────────┐
│   Todo Manager          │
│   (In-memory list)      │
└─────────────────────────┘
```

### Phase II: Web Application
```
┌─────────────────────────┐
│   Next.js Frontend      │
│   (React + Tailwind)    │
└───────────┬─────────────┘
            │ HTTP/REST
┌───────────▼─────────────┐
│   FastAPI Backend       │
│   (SQLModel + Auth)     │
└───────────┬─────────────┘
            │ SQL
┌───────────▼─────────────┐
│   Neon PostgreSQL       │
└─────────────────────────┘
```

### Phase III: AI Chatbot
```
┌─────────────────────────┐
│   ChatKit UI            │
└───────────┬─────────────┘
            │
┌───────────▼─────────────┐
│   MCP Server            │
│   (Todo Tools)          │
└───────────┬─────────────┘
            │
┌───────────▼─────────────┐
│   OpenAI Agents SDK     │
└───────────┬─────────────┘
            │ REST API
┌───────────▼─────────────┐
│   Phase II Backend      │
└─────────────────────────┘
```

### Phase IV: Local Kubernetes
```
┌─────────────────────────┐
│   Minikube Cluster      │
│  ┌─────────────────┐    │
│  │  Ingress        │    │
│  └────────┬────────┘    │
│           │             │
│  ┌────────▼────────┐    │
│  │  Frontend Pod   │    │
│  └────────┬────────┘    │
│           │             │
│  ┌────────▼────────┐    │
│  │  Backend Pod    │    │
│  └────────┬────────┘    │
│           │             │
│  ┌────────▼────────┐    │
│  │  PostgreSQL     │    │
│  └─────────────────┘    │
└─────────────────────────┘
```

### Phase V: Cloud-Native
```
┌──────────────────────────────────────────┐
│   Cloud Kubernetes (DOKS/GCP/Azure)      │
│                                          │
│  ┌──────────────┐    ┌──────────────┐   │
│  │  Frontend    │    │  Backend     │   │
│  │  Service     │◄───┤  Service     │   │
│  └──────────────┘    └──────┬───────┘   │
│                             │            │
│  ┌──────────────────────────▼─────────┐  │
│  │         Dapr Sidecar               │  │
│  │  ┌────────────┐  ┌──────────────┐  │  │
│  │  │  Pub/Sub   │  │  State Store │  │  │
│  │  └─────┬──────┘  └──────────────┘  │  │
│  └────────┼─────────────────────────┘  │
│           │                            │
│  ┌────────▼────────┐                   │
│  │  Kafka/Redpanda │                   │
│  └─────────────────┘                   │
└──────────────────────────────────────────┘
```

## Data Models

### Core Todo Entity
```typescript
interface Todo {
  id: string;
  title: string;
  description?: string;
  completed: boolean;
  createdAt: Date;
  updatedAt: Date;

  // Phase V additions
  priority?: 'low' | 'medium' | 'high';
  tags?: string[];
  dueDate?: Date;
  recurring?: RecurringPattern;
  reminders?: Reminder[];
}
```

## API Design

### REST Endpoints (Phase II+)
- `GET /todos` - List all todos
- `POST /todos` - Create new todo
- `GET /todos/:id` - Get single todo
- `PUT /todos/:id` - Update todo
- `DELETE /todos/:id` - Delete todo
- `PATCH /todos/:id/complete` - Mark as complete

### Event Schema (Phase V)
```json
{
  "eventType": "todo.created",
  "timestamp": "2025-12-25T10:00:00Z",
  "payload": {
    "todoId": "uuid",
    "userId": "uuid",
    "data": { }
  }
}
```

## Security

### Phase II+
- JWT-based authentication
- HTTPS only
- CORS configuration
- Rate limiting
- Input validation

### Phase V
- Service-to-service auth (mTLS)
- API gateway
- Secrets management
- Network policies
