# Phase II: Authentication & Authorization

## Overview
Implement user authentication system with JWT tokens and NextAuth.js.

## Technology Stack
- **Frontend**: NextAuth.js v5
- **Backend**: JWT tokens with FastAPI
- **Storage**: Neon PostgreSQL

## User Registration

### Endpoint
```
POST /api/auth/register
```

### Request
```json
{
  "email": "user@example.com",
  "password": "SecurePass123!",
  "name": "John Doe"
}
```

### Response
```json
{
  "id": "uuid",
  "email": "user@example.com",
  "name": "John Doe",
  "createdAt": "2025-12-25T10:00:00Z"
}
```

### Validation
- Email: Valid format, unique
- Password: Min 8 chars, 1 uppercase, 1 number, 1 special char
- Name: 1-100 chars
- Hash password with bcrypt

## User Login

### Endpoint
```
POST /api/auth/login
```

### Request
```json
{
  "email": "user@example.com",
  "password": "SecurePass123!"
}
```

### Response
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer",
  "expires_in": 3600,
  "user": {
    "id": "uuid",
    "email": "user@example.com",
    "name": "John Doe"
  }
}
```

## JWT Token Structure
```json
{
  "sub": "user-uuid",
  "email": "user@example.com",
  "exp": 1735210800,
  "iat": 1735207200
}
```

### Token Configuration
- Algorithm: HS256
- Secret: Environment variable
- Expiration: 1 hour
- Refresh token: 7 days

## Protected Endpoints
All todo endpoints require authentication:
```
Authorization: Bearer <token>
```

### Middleware
```python
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer

security = HTTPBearer()

async def get_current_user(token: str = Depends(security)):
    # Verify JWT token
    # Extract user ID
    # Return user
```

## Frontend Authentication

### NextAuth Configuration
```typescript
// app/api/auth/[...nextauth]/route.ts
import NextAuth from "next-auth";
import CredentialsProvider from "next-auth/providers/credentials";

export const authOptions = {
  providers: [
    CredentialsProvider({
      name: "Credentials",
      credentials: {
        email: {},
        password: {}
      },
      async authorize(credentials) {
        // Call backend /api/auth/login
        // Return user object
      }
    })
  ],
  callbacks: {
    async jwt({ token, user }) {
      // Store JWT token
    },
    async session({ session, token }) {
      // Add user to session
    }
  }
};
```

### Protected Pages
```typescript
import { getServerSession } from "next-auth";
import { redirect } from "next/navigation";

export default async function DashboardPage() {
  const session = await getServerSession(authOptions);

  if (!session) {
    redirect("/login");
  }

  return <Dashboard />;
}
```

## Security Requirements
- Passwords hashed with bcrypt (cost factor 12)
- JWT secret stored in environment variable
- HTTPS only in production
- CORS configured for frontend domain
- Rate limiting on login endpoint (5 attempts per minute)
- Secure HTTP-only cookies for tokens
- CSRF protection enabled

## User Model
```python
from sqlmodel import SQLModel, Field
from datetime import datetime
import uuid

class User(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    email: str = Field(unique=True, index=True)
    name: str
    password_hash: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
```

## Error Handling
- 400: Invalid input
- 401: Invalid credentials
- 403: Forbidden
- 409: Email already exists
- 422: Validation error

## Success Criteria
- Users can register and login
- JWT tokens are properly validated
- Protected endpoints require authentication
- Password requirements enforced
- Secure token storage
- Session management works on frontend
