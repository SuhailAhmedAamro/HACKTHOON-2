# Hackathon II: Todo Spec-Driven Development

A todo application that evolves from a simple console app to a cloud-native, AI-powered system across 5 progressive phases.

## Overview

This monorepo demonstrates **spec-driven development** using GitHub Spec-Kit Plus and Claude Code. Each phase is a complete, self-contained implementation with its own specifications, tests, and documentation.

## Project Evolution

```
Phase I      Phase II        Phase III      Phase IV          Phase V
Console  →   Web App     →   AI Chatbot →   Kubernetes   →   Cloud-Native
(Python)     (Next.js)       (MCP+AI)       (Docker+K8s)     (Kafka+Dapr)
In-Memory    PostgreSQL      Phase II API   Minikube         Multi-Cloud
```

## Phases

### Phase I: Console Todo App ✅
**Deadline**: December 7, 2025

A Python command-line application with beautiful Rich formatting.

- **Tech**: Python 3.11+, Rich, pytest
- **Features**: CRUD operations, in-memory storage
- **Path**: `implementations/phase1-console/`
- **Docs**: [Phase I README](implementations/phase1-console/README.md)

```bash
python -m src.main add "Buy groceries"
python -m src.main list
```

### Phase II: Web Application 🚧
**Deadline**: December 14, 2025

Full-stack web application with authentication and database persistence.

- **Tech**: Next.js 14, FastAPI, Neon PostgreSQL
- **Features**: User auth, REST API, responsive UI
- **Path**: `implementations/phase2-web/`
- **Docs**: [Phase II README](implementations/phase2-web/README.md)

```bash
# Frontend: http://localhost:3000
# Backend: http://localhost:8000/docs
```

### Phase III: AI Chatbot 🚧
**Deadline**: December 21, 2025

AI-powered chatbot interface using MCP and OpenAI Agents SDK.

- **Tech**: MCP Server, OpenAI Agents, ChatKit
- **Features**: Natural language todo management
- **Path**: `implementations/phase3-chatbot/`
- **Docs**: [Phase III README](implementations/phase3-chatbot/README.md)

```
User: Create a todo to buy milk
Bot: ✓ Created "Buy milk"
```

### Phase IV: Local Kubernetes 🚧
**Deadline**: January 4, 2026

Containerized deployment on local Kubernetes cluster.

- **Tech**: Docker, Kubernetes, Minikube, Helm
- **Features**: Container orchestration, service mesh
- **Path**: `implementations/phase4-local-k8s/`
- **Docs**: [Phase IV README](implementations/phase4-local-k8s/README.md)

```bash
minikube start
helm install todo-app ./helm/todo-app
```

### Phase V: Cloud-Native 🚧
**Deadline**: January 18, 2026

Production-ready cloud deployment with event-driven architecture.

- **Tech**: Kafka, Dapr, Multi-cloud K8s, GitHub Actions
- **Features**: Event streaming, auto-scaling, monitoring
- **Path**: `implementations/phase5-cloud/`
- **Docs**: [Phase V README](implementations/phase5-cloud/README.md)

```bash
kubectl apply -f kubernetes/digitalocean/
```

## Repository Structure

```
hackathon-todo/
├── .spec-kit/                  # Spec-Kit configuration
│   └── config.yaml             # Phase mappings
│
├── specs/                      # All specifications
│   ├── overview.md             # Project vision
│   ├── architecture.md         # System design
│   └── phases/                 # Phase-specific specs
│       ├── phase1-console/     # Phase I specs
│       ├── phase2-web/         # Phase II specs
│       ├── phase3-chatbot/     # Phase III specs
│       ├── phase4-local-k8s/   # Phase IV specs
│       └── phase5-cloud/       # Phase V specs
│
├── implementations/            # Separate implementations
│   ├── phase1-console/         # ⭐ Python CLI
│   ├── phase2-web/             # ⭐ Next.js + FastAPI
│   ├── phase3-chatbot/         # ⭐ MCP + AI
│   ├── phase4-local-k8s/       # ⭐ Kubernetes
│   └── phase5-cloud/           # ⭐ Cloud-native
│
├── shared/                     # Shared utilities
├── documentation/              # Project documentation
│   ├── submission-guides/      # How to submit each phase
│   ├── demo-scripts/           # 90-second demo scripts
│   └── judge-guidelines/       # Evaluation criteria
│
├── tools/                      # Development tools
│   ├── spec-generator/
│   ├── code-review/
│   └── deployment-checker/
│
├── .github/workflows/          # CI/CD pipelines
├── CLAUDE.md                   # Claude Code instructions
└── README.md                   # This file
```

## Quick Start

### Working on a Specific Phase

Each phase is independent. Navigate to the phase you want to work on:

```bash
# Phase I
cd implementations/phase1-console/
cat CLAUDE.md  # Read implementation guide
cat README.md  # Read usage instructions

# Phase II
cd implementations/phase2-web/
cat frontend/CLAUDE.md
cat backend/CLAUDE.md

# And so on...
```

### Reading Specifications

All specs are in the `specs/` directory:

```bash
# View all Phase I specs
ls specs/phases/phase1-console/

# Read a specific spec
cat specs/phases/phase1-console/01-todo-crud.md
```

### Using Claude Code

This project is designed for use with Claude Code:

1. **Read CLAUDE.md** in the root and phase folders
2. **Read specifications** before implementing
3. **Follow the guides** in each implementation folder
4. **Test as you go**
5. **Submit using submission guides**

## Key Principles

### 1. Spec-Driven Development
- Write specifications BEFORE code
- Implement to match specs exactly
- Test against spec requirements
- Document any deviations

### 2. Phase Independence
- Each phase is self-contained
- Separate folder per phase
- Independent testing and deployment
- Judges review phases separately

### 3. Progressive Evolution
- Each phase builds conceptually on previous
- Technology stack evolves
- Complexity increases gradually
- Final phase is production-ready

### 4. Quality Standards
- 80%+ test coverage per phase
- Comprehensive documentation
- Clean, readable code
- Professional presentation

## Technology Stack

| Phase | Frontend | Backend | Database | Deployment |
|-------|----------|---------|----------|------------|
| I | CLI (Rich) | Python | In-memory | Local |
| II | Next.js | FastAPI | PostgreSQL | Local |
| III | ChatKit | MCP+AI | PostgreSQL | Local |
| IV | Next.js | FastAPI | PostgreSQL | Minikube |
| V | Next.js | FastAPI | PostgreSQL | Cloud K8s |

## Submission Process

Each phase requires:
1. ✅ Complete implementation
2. ✅ All tests passing (80%+ coverage)
3. ✅ Documentation complete
4. ✅ 90-second demo video
5. ✅ Submission form filled

See `documentation/submission-guides/` for phase-specific details.

## Submission Timeline

| Phase | Deadline | Status |
|-------|----------|--------|
| Phase I: Console | Dec 7, 2025 | 🚧 In Progress |
| Phase II: Web | Dec 14, 2025 | 📋 Planned |
| Phase III: Chatbot | Dec 21, 2025 | 📋 Planned |
| Phase IV: Kubernetes | Jan 4, 2026 | 📋 Planned |
| Phase V: Cloud | Jan 18, 2026 | 📋 Planned |

## Judging Criteria

Each phase is judged on:

- **Functionality** (40%): All features work correctly
- **Code Quality** (30%): Clean, well-organized code
- **Testing** (20%): Comprehensive test coverage
- **Documentation** (10%): Clear docs and comments

## Tools & Technologies

### Development Tools
- **GitHub Spec-Kit Plus**: Specification management
- **Claude Code**: AI-assisted development
- **pytest**: Python testing
- **Jest**: JavaScript testing

### Phase-Specific Tools
- **Phase I**: Rich (CLI formatting)
- **Phase II**: Next.js, FastAPI, SQLModel
- **Phase III**: MCP SDK, OpenAI Agents
- **Phase IV**: Docker, Kubernetes, Helm
- **Phase V**: Kafka, Dapr, Prometheus

## Getting Started

### 1. Clone Repository
```bash
git clone https://github.com/yourusername/hackathon-todo.git
cd hackathon-todo
```

### 2. Choose a Phase
```bash
cd implementations/phase1-console/
```

### 3. Read Documentation
```bash
cat CLAUDE.md       # Implementation guide
cat README.md       # Usage instructions
cat ../../specs/phases/phase1-console/*.md  # Specifications
```

### 4. Start Implementing
Follow the phase-specific CLAUDE.md for step-by-step guidance.

## Documentation

- **Root CLAUDE.md**: Overall project guidance
- **Phase CLAUDE.md**: Implementation instructions per phase
- **Specs**: Detailed requirements in `specs/phases/`
- **Submission Guides**: How to submit in `documentation/submission-guides/`
- **Demo Scripts**: Video scripts in `documentation/demo-scripts/`

## Contributing

This is a hackathon project following strict spec-driven development:

1. Read specifications first
2. Implement according to specs
3. Test thoroughly
4. Document completely
5. Submit on time

## Support

- **Specs**: Check `specs/phases/{phase}/` for requirements
- **Implementation**: See `CLAUDE.md` in each phase folder
- **Issues**: Create a GitHub issue
- **Questions**: Refer to documentation/

## License

MIT License - see LICENSE file for details

## Credits

Built for Hackathon II demonstrating:
- Spec-driven development
- Claude Code usage
- GitHub Spec-Kit Plus
- Progressive system evolution

---

**Current Phase**: Phase I (Console App)
**Next Deadline**: December 7, 2025

Start with `implementations/phase1-console/` and follow the CLAUDE.md guide!
