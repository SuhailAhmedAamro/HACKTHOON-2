# Phase II: Frontend - Claude Code Instructions

## Project Context
This is the Next.js frontend for Phase II of the Hackathon Todo application.

## Implementation Path
**Current directory**: `implementations/phase2-web/frontend/`

## Specifications
Read these specs BEFORE implementing:
- `../../../specs/phases/phase2-web/01-authentication.md`
- `../../../specs/phases/phase2-web/03-web-ui.md`

## Technology Stack
- Next.js 14 (App Router)
- TypeScript
- Tailwind CSS
- NextAuth.js v5
- shadcn/ui components
- React Hook Form + Zod
- Lucide React (icons)

## Implementation Steps

### 1. Setup
```bash
npm install next@14 react react-dom typescript
npm install -D tailwindcss postcss autoprefixer
npm install next-auth@beta zod react-hook-form @hookform/resolvers/zod
npm install lucide-react
```

### 2. Configure Tailwind
```bash
npx tailwindcss init -p
```

### 3. Project Structure
```
frontend/
├── app/
│   ├── layout.tsx          # Root layout
│   ├── page.tsx            # Landing page
│   ├── login/
│   │   └── page.tsx        # Login page
│   ├── register/
│   │   └── page.tsx        # Register page
│   ├── dashboard/
│   │   └── page.tsx        # Main todo interface
│   └── api/
│       └── auth/
│           └── [...nextauth]/
│               └── route.ts  # NextAuth config
├── components/
│   ├── TodoForm.tsx        # Add todo form
│   ├── TodoItem.tsx        # Todo list item
│   ├── TodoList.tsx        # Todo list container
│   ├── Header.tsx          # Navigation header
│   └── ui/                 # shadcn/ui components
├── lib/
│   ├── api.ts              # API client functions
│   ├── auth.ts             # NextAuth config
│   └── utils.ts            # Utility functions
├── public/                 # Static assets
├── package.json
├── tsconfig.json
├── tailwind.config.js
└── next.config.js
```

### 4. Key Implementation Files

#### app/layout.tsx
```typescript
import { Inter } from 'next/font/google';
import './globals.css';
import { Providers } from './providers';

const inter = Inter({ subsets: ['latin'] });

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className={inter.className}>
        <Providers>{children}</Providers>
      </body>
    </html>
  );
}
```

#### lib/api.ts
```typescript
const API_BASE = process.env.NEXT_PUBLIC_API_URL;

export async function getTodos(token: string) {
  const res = await fetch(`${API_BASE}/api/todos`, {
    headers: { 'Authorization': `Bearer ${token}` },
  });
  if (!res.ok) throw new Error('Failed to fetch');
  return res.json();
}

export async function createTodo(token: string, data: {
  title: string;
  description?: string;
}) {
  const res = await fetch(`${API_BASE}/api/todos`, {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${token}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(data),
  });
  if (!res.ok) throw new Error('Failed to create');
  return res.json();
}
```

### 5. Authentication with NextAuth

#### app/api/auth/[...nextauth]/route.ts
```typescript
import NextAuth from "next-auth";
import CredentialsProvider from "next-auth/providers/credentials";

const handler = NextAuth({
  providers: [
    CredentialsProvider({
      name: "Credentials",
      credentials: {
        email: { label: "Email", type: "email" },
        password: { label: "Password", type: "password" }
      },
      async authorize(credentials) {
        const res = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/api/auth/login`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(credentials),
        });

        const data = await res.json();

        if (res.ok && data.access_token) {
          return {
            id: data.user.id,
            email: data.user.email,
            name: data.user.name,
            accessToken: data.access_token,
          };
        }

        return null;
      }
    })
  ],
  callbacks: {
    async jwt({ token, user }) {
      if (user) {
        token.accessToken = user.accessToken;
      }
      return token;
    },
    async session({ session, token }) {
      session.accessToken = token.accessToken;
      return session;
    }
  },
  pages: {
    signIn: '/login',
  }
});

export { handler as GET, handler as POST };
```

### 6. Components

#### components/TodoForm.tsx
```typescript
'use client';

import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';

const todoSchema = z.object({
  title: z.string().min(1).max(200),
  description: z.string().max(1000).optional(),
});

type TodoFormData = z.infer<typeof todoSchema>;

export function TodoForm({ onSubmit }: { onSubmit: (data: TodoFormData) => Promise<void> }) {
  const { register, handleSubmit, formState: { errors }, reset } = useForm<TodoFormData>({
    resolver: zodResolver(todoSchema),
  });

  const onFormSubmit = async (data: TodoFormData) => {
    await onSubmit(data);
    reset();
  };

  return (
    <form onSubmit={handleSubmit(onFormSubmit)} className="space-y-4">
      <input
        {...register('title')}
        placeholder="Todo title"
        className="w-full px-4 py-2 border rounded"
      />
      {errors.title && <span className="text-red-500">{errors.title.message}</span>}

      <textarea
        {...register('description')}
        placeholder="Description (optional)"
        className="w-full px-4 py-2 border rounded"
      />

      <button type="submit" className="px-4 py-2 bg-blue-500 text-white rounded">
        Add Todo
      </button>
    </form>
  );
}
```

### 7. Protected Routes

#### app/dashboard/page.tsx
```typescript
import { getServerSession } from 'next-auth';
import { redirect } from 'next/navigation';
import { authOptions } from '@/lib/auth';
import TodoDashboard from '@/components/TodoDashboard';

export default async function DashboardPage() {
  const session = await getServerSession(authOptions);

  if (!session) {
    redirect('/login');
  }

  return <TodoDashboard />;
}
```

## Critical Requirements

### Responsive Design
- Mobile-first approach
- Breakpoints: sm (640px), md (768px), lg (1024px)
- Touch-friendly buttons (min 44x44px)

### Accessibility
- Semantic HTML
- ARIA labels
- Keyboard navigation
- Focus states
- Color contrast WCAG AA

### Error Handling
- Loading states for async operations
- Error messages for failed requests
- Form validation errors
- Network error handling

### State Management
- Use React hooks (useState, useEffect)
- Session management with NextAuth
- Optimistic UI updates

## Environment Variables
```bash
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXTAUTH_URL=http://localhost:3000
NEXTAUTH_SECRET=your-secret-here
```

## Commands
```bash
# Development
npm run dev

# Build
npm run build

# Start production
npm start

# Lint
npm run lint

# Format
npm run format
```

## Success Criteria
- [ ] All pages render correctly
- [ ] Authentication flow works
- [ ] All CRUD operations functional
- [ ] Responsive on mobile/tablet/desktop
- [ ] Form validation working
- [ ] Error handling in place
- [ ] Loading states implemented
- [ ] Clean, modern UI

## Tips
- Use shadcn/ui for consistent components
- Implement loading.tsx and error.tsx
- Use Server Components where possible
- Client Components for interactivity
- Optimize images with next/image
