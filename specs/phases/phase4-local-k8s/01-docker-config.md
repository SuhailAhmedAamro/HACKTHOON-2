# Phase IV: Docker Configuration

## Overview
Containerize frontend and backend applications for Kubernetes deployment.

## Docker Images

### Frontend Dockerfile
```dockerfile
# frontend/Dockerfile
FROM node:20-alpine AS builder

WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build

FROM node:20-alpine AS runner

WORKDIR /app

ENV NODE_ENV=production

COPY --from=builder /app/public ./public
COPY --from=builder /app/.next/standalone ./
COPY --from=builder /app/.next/static ./.next/static

EXPOSE 3000

CMD ["node", "server.js"]
```

### Backend Dockerfile
```dockerfile
# backend/Dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Database (PostgreSQL)
```dockerfile
# Use official PostgreSQL image
FROM postgres:16-alpine

# Copy init scripts
COPY init.sql /docker-entrypoint-initdb.d/
```

## Docker Compose

### Development Setup
```yaml
# docker-compose.yml
version: '3.8'

services:
  database:
    image: postgres:16-alpine
    environment:
      POSTGRES_DB: todoapp
      POSTGRES_USER: todouser
      POSTGRES_PASSWORD: todopass
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./database/init.sql:/docker-entrypoint-initdb.d/init.sql
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U todouser"]
      interval: 10s
      timeout: 5s
      retries: 5

  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    environment:
      DATABASE_URL: postgresql://todouser:todopass@database:5432/todoapp
      JWT_SECRET: your-secret-key
      CORS_ORIGINS: http://localhost:3000
    ports:
      - "8000:8000"
    depends_on:
      database:
        condition: service_healthy
    volumes:
      - ./backend:/app
    command: uvicorn main:app --host 0.0.0.0 --port 8000 --reload

  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
    environment:
      NEXT_PUBLIC_API_URL: http://localhost:8000
      NEXTAUTH_URL: http://localhost:3000
      NEXTAUTH_SECRET: your-nextauth-secret
    ports:
      - "3000:3000"
    depends_on:
      - backend
    volumes:
      - ./frontend:/app
      - /app/node_modules

volumes:
  postgres_data:
```

## Build Commands

### Build Images
```bash
# Build all images
docker-compose build

# Build specific service
docker-compose build backend

# Build without cache
docker-compose build --no-cache
```

### Run Services
```bash
# Start all services
docker-compose up

# Start in detached mode
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Stop and remove volumes
docker-compose down -v
```

## Multi-stage Builds

### Optimized Frontend Build
```dockerfile
FROM node:20-alpine AS deps
WORKDIR /app
COPY package*.json ./
RUN npm ci

FROM node:20-alpine AS builder
WORKDIR /app
COPY --from=deps /app/node_modules ./node_modules
COPY . .
RUN npm run build

FROM node:20-alpine AS runner
WORKDIR /app
ENV NODE_ENV=production
COPY --from=builder /app/public ./public
COPY --from=builder /app/.next/standalone ./
COPY --from=builder /app/.next/static ./.next/static
EXPOSE 3000
CMD ["node", "server.js"]
```

## Image Optimization

### .dockerignore Files
```
# frontend/.dockerignore
node_modules
.next
.git
.env.local
*.md
.vscode

# backend/.dockerignore
__pycache__
*.pyc
.git
.env
.venv
*.md
.pytest_cache
```

### Layer Caching
- Copy dependency files first
- Install dependencies before copying source
- Use multi-stage builds
- Minimize layer count

## Health Checks

### Backend Health Check
```dockerfile
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD curl -f http://localhost:8000/health || exit 1
```

### Frontend Health Check
```dockerfile
HEALTHCHECK --interval=30s --timeout=3s --start-period=10s --retries=3 \
  CMD node healthcheck.js || exit 1
```

## Environment Variables

### Backend .env
```bash
DATABASE_URL=postgresql://user:pass@host:5432/db
JWT_SECRET=your-secret-here
JWT_ALGORITHM=HS256
JWT_EXPIRATION=3600
CORS_ORIGINS=http://localhost:3000
```

### Frontend .env
```bash
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXTAUTH_URL=http://localhost:3000
NEXTAUTH_SECRET=your-nextauth-secret
```

## Registry

### Push to Docker Hub
```bash
# Tag images
docker tag todo-frontend:latest username/todo-frontend:v1.0
docker tag todo-backend:latest username/todo-backend:v1.0

# Push to registry
docker push username/todo-frontend:v1.0
docker push username/todo-backend:v1.0
```

### Private Registry
```bash
# Tag for private registry
docker tag todo-frontend:latest registry.example.com/todo-frontend:v1.0

# Login and push
docker login registry.example.com
docker push registry.example.com/todo-frontend:v1.0
```

## Security

### Best Practices
- Use official base images
- Run as non-root user
- Scan images for vulnerabilities
- Use specific version tags
- Minimize image size
- Don't include secrets in images

### Non-root User
```dockerfile
FROM python:3.11-slim

RUN useradd -m -u 1000 appuser
USER appuser

WORKDIR /home/appuser/app
```

## Success Criteria
- All services containerized
- Docker Compose working
- Images optimized (<500MB each)
- Health checks configured
- .dockerignore files in place
- Documentation complete
- Images pushed to registry
