# Phase II: Web UI Specification

## Overview
Modern, responsive web interface built with Next.js 14, TypeScript, and Tailwind CSS.

## Technology Stack
- **Framework**: Next.js 14 (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **UI Components**: shadcn/ui
- **Icons**: Lucide React
- **Forms**: React Hook Form + Zod validation

## Pages

### Landing Page (`/`)
- Hero section
- Feature highlights
- Call-to-action buttons
- Login/Register links

### Login Page (`/login`)
```typescript
// app/login/page.tsx
<form>
  <input type="email" placeholder="Email" />
  <input type="password" placeholder="Password" />
  <button>Sign In</button>
  <a href="/register">Don't have an account?</a>
</form>
```

### Register Page (`/register`)
```typescript
<form>
  <input type="text" placeholder="Name" />
  <input type="email" placeholder="Email" />
  <input type="password" placeholder="Password" />
  <button>Create Account</button>
</form>
```

### Dashboard (`/dashboard`)
Protected route - requires authentication

#### Layout
```
┌─────────────────────────────────────────┐
│  Header (Todo App | User Menu)         │
├─────────────────────────────────────────┤
│  ┌─────────────────────────────────┐   │
│  │  Add New Todo Form              │   │
│  └─────────────────────────────────┘   │
│                                         │
│  Filters: [All] [Active] [Completed]   │
│                                         │
│  ┌─────────────────────────────────┐   │
│  │  □ Buy groceries          [✓][×]│   │
│  │  Milk, eggs, bread               │   │
│  ├─────────────────────────────────┤   │
│  │  ☑ Finish homework        [✓][×]│   │
│  │  Math and Science                │   │
│  └─────────────────────────────────┘   │
│                                         │
│  Showing 2 of 2 todos                  │
└─────────────────────────────────────────┘
```

## Components

### TodoForm
```typescript
interface TodoFormProps {
  onSubmit: (data: TodoCreate) => Promise<void>;
}

export function TodoForm({ onSubmit }: TodoFormProps) {
  // Title input
  // Description textarea
  // Submit button
  // Loading state
  // Error display
}
```

### TodoItem
```typescript
interface TodoItemProps {
  todo: Todo;
  onToggle: (id: string) => Promise<void>;
  onDelete: (id: string) => Promise<void>;
  onEdit: (id: string, data: TodoUpdate) => Promise<void>;
}

export function TodoItem({ todo, onToggle, onDelete, onEdit }: TodoItemProps) {
  // Checkbox for completion
  // Title display/edit
  // Description display/edit
  // Delete button
  // Edit mode toggle
}
```

### TodoList
```typescript
interface TodoListProps {
  todos: Todo[];
  filter: 'all' | 'active' | 'completed';
  onToggle: (id: string) => Promise<void>;
  onDelete: (id: string) => Promise<void>;
}

export function TodoList({ todos, filter, onToggle, onDelete }: TodoListProps) {
  // Filter todos based on status
  // Map to TodoItem components
  // Empty state
  // Loading state
}
```

### Header
```typescript
export function Header() {
  // App logo/title
  // User menu dropdown
  // Logout button
}
```

## Styling

### Color Scheme
```css
:root {
  --primary: #3b82f6;      /* Blue */
  --success: #10b981;      /* Green */
  --danger: #ef4444;       /* Red */
  --warning: #f59e0b;      /* Orange */
  --background: #ffffff;   /* White */
  --foreground: #1f2937;   /* Dark gray */
}
```

### Tailwind Configuration
```javascript
// tailwind.config.js
module.exports = {
  theme: {
    extend: {
      colors: {
        primary: '#3b82f6',
        success: '#10b981',
        danger: '#ef4444',
      }
    }
  }
}
```

## Form Validation

### Zod Schema
```typescript
import { z } from 'zod';

export const todoSchema = z.object({
  title: z.string()
    .min(1, 'Title is required')
    .max(200, 'Title too long'),
  description: z.string()
    .max(1000, 'Description too long')
    .optional(),
});

type TodoFormData = z.infer<typeof todoSchema>;
```

### React Hook Form
```typescript
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';

const { register, handleSubmit, formState: { errors } } = useForm({
  resolver: zodResolver(todoSchema),
});
```

## State Management

### Client-side State
```typescript
'use client';

import { useState, useEffect } from 'react';
import { useSession } from 'next-auth/react';

export default function DashboardPage() {
  const { data: session } = useSession();
  const [todos, setTodos] = useState<Todo[]>([]);
  const [filter, setFilter] = useState<'all' | 'active' | 'completed'>('all');
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    fetchTodos();
  }, [session]);

  async function fetchTodos() {
    // API call
  }

  async function createTodo(data: TodoCreate) {
    // API call
    // Update state
  }

  async function toggleTodo(id: string) {
    // API call
    // Update state
  }

  async function deleteTodo(id: string) {
    // API call
    // Update state
  }

  return (
    <>
      <TodoForm onSubmit={createTodo} />
      <FilterButtons filter={filter} setFilter={setFilter} />
      <TodoList
        todos={filteredTodos}
        filter={filter}
        onToggle={toggleTodo}
        onDelete={deleteTodo}
      />
    </>
  );
}
```

## API Integration

### API Client
```typescript
// lib/api.ts
const API_BASE = process.env.NEXT_PUBLIC_API_URL;

export async function getTodos(token: string): Promise<Todo[]> {
  const res = await fetch(`${API_BASE}/api/todos`, {
    headers: {
      'Authorization': `Bearer ${token}`,
    },
  });
  if (!res.ok) throw new Error('Failed to fetch todos');
  return res.json();
}

export async function createTodo(token: string, data: TodoCreate): Promise<Todo> {
  const res = await fetch(`${API_BASE}/api/todos`, {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${token}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(data),
  });
  if (!res.ok) throw new Error('Failed to create todo');
  return res.json();
}
```

## Responsive Design
- Mobile-first approach
- Breakpoints: sm (640px), md (768px), lg (1024px)
- Touch-friendly buttons (min 44x44px)
- Hamburger menu on mobile

## Accessibility
- Semantic HTML
- ARIA labels
- Keyboard navigation
- Focus states
- Color contrast (WCAG AA)

## Loading States
```typescript
{loading ? (
  <div className="flex justify-center">
    <Spinner />
  </div>
) : (
  <TodoList todos={todos} />
)}
```

## Error Handling
```typescript
{error && (
  <Alert variant="destructive">
    <AlertTitle>Error</AlertTitle>
    <AlertDescription>{error.message}</AlertDescription>
  </Alert>
)}
```

## Success Criteria
- Responsive design works on mobile/tablet/desktop
- All CRUD operations functional
- Form validation works
- Loading and error states
- Authentication flow works
- Clean, modern UI
- Accessible
