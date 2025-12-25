# HACKATHON II: Todo Spec-Driven Development - MONOREPO

## Project Overview
This is a **MONOREPO** with **SEPARATE implementations** for each phase of the hackathon. Each phase is self-contained and independently judged.

## Repository Philosophy
- **Single Repository**: All phases in one GitHub repo
- **Phase Separation**: Each phase has its own implementation folder
- **Spec-Driven**: Specifications written BEFORE code
- **Judge-Friendly**: Easy for judges to review each phase independently
- **Progressive Evolution**: Each phase builds conceptually on previous ones

## Structure Philosophy
```
hackathon-todo/                      # MAIN MONOREPO
├── specs/                          # ALL SPECIFICATIONS
│   └── phases/                     # Phase-specific specs
│       ├── phase1-console/
│       ├── phase2-web/
│       ├── phase3-chatbot/
│       ├── phase4-local-k8s/
│       └── phase5-cloud/
│
├── implementations/                # SEPARATE IMPLEMENTATIONS
│   ├── phase1-console/            # ⭐ Python CLI app
│   ├── phase2-web/                # ⭐ Next.js + FastAPI
│   ├── phase3-chatbot/            # ⭐ MCP + AI Agents
│   ├── phase4-local-k8s/          # ⭐ Docker + Kubernetes
│   └── phase5-cloud/              # ⭐ Cloud-native + Kafka
│
├── shared/                         # Shared utilities
├── documentation/                  # Project docs
└── tools/                         # Development tools
```

## Phase Implementation Paths

### Phase I: Console App
**Path**: `implementations/phase1-console/`
**Tech**: Python 3.11+, Rich, pytest
**Specs**: `specs/phases/phase1-console/`
**CLAUDE.md**: `implementations/phase1-console/CLAUDE.md`

**To implement Phase I**:
```bash
cd implementations/phase1-console
# Read CLAUDE.md for detailed instructions
# Read specs in ../../specs/phases/phase1-console/
```

### Phase II: Web Application
**Path**: `implementations/phase2-web/`
**Tech**: Next.js 14, FastAPI, Neon PostgreSQL
**Specs**: `specs/phases/phase2-web/`

**Frontend CLAUDE.md**: `implementations/phase2-web/frontend/CLAUDE.md`
**Backend CLAUDE.md**: `implementations/phase2-web/backend/CLAUDE.md`

**To implement Phase II**:
```bash
cd implementations/phase2-web
# Read frontend/CLAUDE.md and backend/CLAUDE.md
# Read specs in ../../specs/phases/phase2-web/
```

### Phase III: AI Chatbot
**Path**: `implementations/phase3-chatbot/`
**Tech**: MCP Server, OpenAI Agents SDK, ChatKit
**Specs**: `specs/phases/phase3-chatbot/`
**CLAUDE.md**: `implementations/phase3-chatbot/CLAUDE.md`

### Phase IV: Local Kubernetes
**Path**: `implementations/phase4-local-k8s/`
**Tech**: Docker, Kubernetes, Minikube, Helm
**Specs**: `specs/phases/phase4-local-k8s/`
**CLAUDE.md**: `implementations/phase4-local-k8s/CLAUDE.md`

### Phase V: Cloud-Native
**Path**: `implementations/phase5-cloud/`
**Tech**: Kafka, Dapr, Multi-cloud K8s, GitHub Actions
**Specs**: `specs/phases/phase5-cloud/`
**CLAUDE.md**: `implementations/phase5-cloud/CLAUDE.md`

## How to Work with Claude Code

### 1. Start with Specifications
ALWAYS read specs BEFORE writing code:
```bash
# For Phase I
cat specs/phases/phase1-console/01-todo-crud.md
cat specs/phases/phase1-console/02-console-ui.md
cat specs/phases/phase1-console/03-testing.md
```

### 2. Navigate to Implementation Folder
```bash
cd implementations/phase1-console/
```

### 3. Read Phase-Specific CLAUDE.md
Each implementation folder has its own CLAUDE.md with:
- Technology stack
- Implementation steps
- File structure
- Key code examples
- Success criteria

### 4. Implement According to Specs
- Follow spec requirements exactly
- Use CLAUDE.md as implementation guide
- Test continuously
- Document as you go

### 5. Submit According to Submission Guide
See `documentation/submission-guides/phase{N}-submission.md`

## Important Guidelines

### Spec-Driven Development
1. **Read specs first**: Understand requirements before coding
2. **Implement to spec**: Code should match specifications exactly
3. **Test against spec**: Verify all requirements are met
4. **Document deviations**: If you must deviate, document why

### Phase Independence
- Each phase is **self-contained**
- Phases don't share code directly
- Judges review each phase separately
- Each has its own README, CLAUDE.md, tests, docs

### GitHub Spec-Kit Plus
This project uses GitHub Spec-Kit Plus for:
- Organizing specifications
- Mapping specs to implementations
- Tracking progress
- Validating completeness

Config: `.spec-kit/config.yaml`

### Claude Code Best Practices
1. **Always read CLAUDE.md** in the implementation folder
2. **Start with specs** before writing code
3. **Test incrementally** as you implement
4. **Follow tech stack** specified for each phase
5. **Use phase-specific tools** (don't mix technologies)
6. **Document thoroughly** in README and comments

## Phase Evolution

### Conceptual Progression
While each phase is separate, they follow a conceptual evolution:

**Phase I → Phase II**: Console to Web
- Same core functionality (todos)
- Different interface (CLI → Web UI)
- Add persistence (in-memory → PostgreSQL)
- Add authentication

**Phase II → Phase III**: Web to AI
- Same backend (reuse Phase II API)
- Different interface (Web UI → Chatbot)
- Add AI capabilities (MCP tools, agents)

**Phase III → Phase IV**: Local to Container
- Same application (Phases II/III)
- Different deployment (local → Kubernetes)
- Add orchestration

**Phase IV → Phase V**: Local to Cloud
- Same containerized app
- Different environment (Minikube → Cloud)
- Add event-driven architecture
- Add advanced features

## Submission Timelines

| Phase | Deadline | Demo Video |
|-------|----------|------------|
| Phase I | Dec 7, 2025 | 90 seconds |
| Phase II | Dec 14, 2025 | 90 seconds |
| Phase III | Dec 21, 2025 | 90 seconds |
| Phase IV | Jan 4, 2026 | 90 seconds |
| Phase V | Jan 18, 2026 | 90 seconds |

## Repository Navigation

### Finding Specs
```bash
# All specs are in specs/phases/{phase-name}/
ls specs/phases/phase1-console/
ls specs/phases/phase2-web/
```

### Finding Implementations
```bash
# All implementations are in implementations/{phase-name}/
cd implementations/phase1-console/
cd implementations/phase2-web/
```

### Finding Documentation
```bash
# Submission guides
ls documentation/submission-guides/

# Demo scripts
ls documentation/demo-scripts/

# Architecture decisions
ls documentation/architecture-decisions/
```

## Common Tasks

### Starting a New Phase
```bash
# 1. Navigate to phase folder
cd implementations/phase{N}-{name}/

# 2. Read CLAUDE.md
cat CLAUDE.md

# 3. Read all specs
cat ../../specs/phases/phase{N}-{name}/*.md

# 4. Start implementing
```

### Running Tests
Each phase has its own test commands (see phase README).

### Preparing Submission
```bash
# Check submission guide
cat documentation/submission-guides/phase{N}-submission.md

# Check submission checklist
cat implementations/phase{N}-{name}/docs/submission-checklist.md
```

## Tools Available

### spec-generator
Auto-generate spec templates
```bash
cd tools/spec-generator
./generate-spec.sh phase6-example
```

### code-review
AI-powered code review
```bash
cd tools/code-review
./review-phase.sh phase1-console
```

### deployment-checker
Pre-submission validation
```bash
cd tools/deployment-checker
./check-phase.sh phase1-console
```

## Getting Help

### Phase-Specific Help
Each implementation folder has:
- `CLAUDE.md` - Implementation guidance
- `README.md` - Usage instructions
- `docs/` - Additional documentation

### Specs
Refer to `specs/phases/{phase}/` for requirements.

### Issues
For questions or issues, create a GitHub issue.

## Success Metrics

### Per Phase
- All specs implemented
- All tests passing (80%+ coverage)
- Documentation complete
- Demo video ready
- Submission checklist complete

### Overall Project
- All 5 phases completed
- Progressive evolution demonstrated
- Clean, well-documented code
- Professional presentation

## License
MIT License

## Credits
Built for Hackathon II using:
- GitHub Spec-Kit Plus
- Claude Code
- Spec-Driven Development principles

---

**Remember**: This is a MONOREPO with SEPARATE implementations per phase. Each phase is independent, self-contained, and separately judged. Use the phase-specific CLAUDE.md files for detailed implementation guidance.
