# Hackathon II: Todo App - Project Overview

## Vision
Build a todo application that evolves through 5 phases, demonstrating spec-driven development with GitHub Spec-Kit Plus and Claude Code.

## Journey
**Phase I** → Console App (In-memory Python CLI)
**Phase II** → Web App (Next.js + FastAPI + Neon DB)
**Phase III** → AI Chatbot (MCP + OpenAI Agents SDK)
**Phase IV** → Local K8s (Docker + Kubernetes + Helm)
**Phase V** → Cloud-Native (Kafka + Dapr + Multi-cloud)

## Core Principles
1. **Spec-Driven Development**: Write specs BEFORE code
2. **Phase Separation**: Each phase is self-contained and independently judged
3. **Monorepo Structure**: Single repository, separate implementations
4. **AI-Assisted Development**: Claude Code guides implementation
5. **Production-Ready**: Each phase is fully functional and deployable

## Technology Stack

### Phase I: Console
- Python 3.11+
- Rich (CLI formatting)
- Pytest (testing)

### Phase II: Web
- Frontend: Next.js 14, TypeScript, Tailwind CSS
- Backend: FastAPI, SQLModel
- Database: Neon (PostgreSQL)
- Auth: NextAuth.js

### Phase III: Chatbot
- MCP Server (Model Context Protocol)
- OpenAI Agents SDK
- ChatKit UI
- Integration with Phase II backend

### Phase IV: Local K8s
- Docker & Docker Compose
- Kubernetes (Minikube)
- Helm Charts
- kubectl-ai

### Phase V: Cloud
- Event Streaming: Kafka/Redpanda
- Service Mesh: Dapr
- Cloud Platforms: DigitalOcean K8s, GCP, Azure
- CI/CD: GitHub Actions
- Monitoring: Prometheus, Grafana

## Success Criteria
Each phase must include:
- Complete specifications
- Working implementation
- Unit and integration tests
- Documentation
- 90-second demo video
- Submission checklist

## Repository Structure
```
hackathon-todo/
├── .spec-kit/              # Spec-Kit configuration
├── specs/                  # All specifications
│   └── phases/             # Phase-wise specs
├── implementations/        # Separate implementation per phase
│   ├── phase1-console/
│   ├── phase2-web/
│   ├── phase3-chatbot/
│   ├── phase4-local-k8s/
│   └── phase5-cloud/
├── shared/                 # Shared utilities
└── documentation/          # Project documentation
```

## Submission Timeline
- **Phase I**: December 7, 2025
- **Phase II**: December 14, 2025
- **Phase III**: December 21, 2025
- **Phase IV**: January 4, 2026
- **Phase V**: January 18, 2026
