# Phase II: Web Todo Application

Full-stack web application with Next.js frontend, FastAPI backend, and PostgreSQL database.

## Architecture
```
┌─────────────────────┐
│  Next.js Frontend   │
│  (Port 3000)        │
└──────────┬──────────┘
           │ HTTP/REST
┌──────────▼──────────┐
│  FastAPI Backend    │
│  (Port 8000)        │
└──────────┬──────────┘
           │ SQL
┌──────────▼──────────┐
│  Neon PostgreSQL    │
└─────────────────────┘
```

## Features
- User authentication (register/login)
- Create, read, update, delete todos
- Mark todos as complete
- Filter by completion status
- Responsive web UI
- RESTful API
- Database persistence
- JWT token authentication

## Technology Stack

### Frontend
- Next.js 14 (App Router)
- TypeScript
- Tailwind CSS
- NextAuth.js
- React Hook Form
- Zod validation

### Backend
- FastAPI
- SQLModel
- Pydantic
- Python 3.11+
- JWT authentication
- bcrypt password hashing

### Database
- Neon (Serverless PostgreSQL)
- SQLModel ORM
- Alembic migrations

## Prerequisites
- Node.js 20+
- Python 3.11+
- Neon account (free tier)
- npm or yarn

## Installation

### 1. Clone Repository
```bash
git clone https://github.com/yourusername/hackathon-todo.git
cd hackathon-todo/implementations/phase2-web
```

### 2. Database Setup

Create a Neon database:
1. Sign up at https://neon.tech
2. Create a new project
3. Copy the connection string

### 3. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env and add your DATABASE_URL and JWT_SECRET

# Run migrations
alembic upgrade head

# Start backend
uvicorn main:app --reload
```

Backend will run on http://localhost:8000

### 4. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Create .env.local file
cp .env.example .env.local
# Edit .env.local and configure

# Start development server
npm run dev
```

Frontend will run on http://localhost:3000

## Environment Variables

### Backend (.env)
```bash
DATABASE_URL=postgresql://user:pass@host/db?sslmode=require
JWT_SECRET=your-secret-key-here
JWT_ALGORITHM=HS256
JWT_EXPIRATION=3600
CORS_ORIGINS=http://localhost:3000
```

### Frontend (.env.local)
```bash
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXTAUTH_URL=http://localhost:3000
NEXTAUTH_SECRET=your-nextauth-secret-here
```

## Usage

### 1. Register an Account
- Navigate to http://localhost:3000/register
- Fill in name, email, and password
- Click "Create Account"

### 2. Login
- Navigate to http://localhost:3000/login
- Enter email and password
- Click "Sign In"

### 3. Manage Todos
- Add todos using the form at the top
- Click checkbox to mark as complete
- Click edit icon to update
- Click delete icon to remove

### 4. Filter Todos
- Click "All" to see all todos
- Click "Active" for pending todos
- Click "Completed" for done todos

## API Documentation

### Swagger UI
Visit http://localhost:8000/docs for interactive API documentation

### Endpoints

#### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user

#### Todos (Protected)
- `GET /api/todos` - List todos
- `POST /api/todos` - Create todo
- `GET /api/todos/{id}` - Get todo
- `PUT /api/todos/{id}` - Update todo
- `PATCH /api/todos/{id}/complete` - Complete todo
- `DELETE /api/todos/{id}` - Delete todo

All protected endpoints require:
```
Authorization: Bearer <jwt-token>
```

## Development

### Running Tests

#### Backend Tests
```bash
cd backend
pytest
pytest --cov=. --cov-report=html
```

#### Frontend Tests
```bash
cd frontend
npm run test
npm run test:coverage
```

### Database Migrations

#### Create Migration
```bash
cd backend
alembic revision --autogenerate -m "Description"
```

#### Apply Migrations
```bash
alembic upgrade head
```

#### Rollback
```bash
alembic downgrade -1
```

### Code Quality

#### Backend
```bash
black .
flake8 .
mypy .
```

#### Frontend
```bash
npm run lint
npm run format
```

## Project Structure

```
phase2-web/
├── frontend/
│   ├── app/              # Next.js App Router
│   ├── components/       # React components
│   ├── lib/              # Utilities, API client
│   ├── public/           # Static assets
│   ├── package.json
│   └── CLAUDE.md
├── backend/
│   ├── routes/           # API routes
│   ├── auth/             # Authentication
│   ├── models.py         # Database models
│   ├── main.py           # FastAPI app
│   ├── requirements.txt
│   └── CLAUDE.md
├── database/
│   ├── migrations/       # Alembic migrations
│   ├── seeds/            # Seed data
│   └── schema.sql
├── tests/                # E2E tests
├── docs/                 # Documentation
└── README.md
```

## Docker Deployment

```bash
# Build and run with Docker Compose
docker-compose up --build

# Run in background
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

## Production Deployment

### Frontend (Vercel)
```bash
cd frontend
vercel deploy
```

### Backend (Railway, Render, etc.)
Configure environment variables and deploy via platform CLI or GitHub integration.

## Specifications
Full specifications in:
- `../../specs/phases/phase2-web/01-authentication.md`
- `../../specs/phases/phase2-web/02-rest-api.md`
- `../../specs/phases/phase2-web/03-web-ui.md`
- `../../specs/phases/phase2-web/04-database.md`

## Troubleshooting

### Database Connection Issues
- Verify DATABASE_URL is correct
- Check Neon project is active
- Ensure SSL mode is set: `?sslmode=require`

### Authentication Issues
- Verify JWT_SECRET matches between sessions
- Check token expiration settings
- Clear browser cookies/localStorage

### CORS Issues
- Verify CORS_ORIGINS includes frontend URL
- Check protocol (http vs https)

## Phase II Submission
- **Deadline**: December 14, 2025
- **Demo Video**: 90 seconds maximum
- **Requirements**: See docs/submission-checklist.md

## Next Phases
- Phase III: AI Chatbot with MCP
- Phase IV: Kubernetes deployment
- Phase V: Cloud-native architecture

## License
MIT License
