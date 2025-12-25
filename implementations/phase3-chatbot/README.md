# Phase III: AI Chatbot Todo Application

AI-powered chatbot interface for managing todos using MCP and OpenAI Agents SDK.

## Architecture
```
┌─────────────────────┐
│   ChatKit UI        │
│   (Frontend)        │
└──────────┬──────────┘
           │
┌──────────▼──────────┐
│   MCP Todo Server   │
│   (Python/Node.js)  │
└──────────┬──────────┘
           │
┌──────────▼──────────┐
│  OpenAI Agents SDK  │
└──────────┬──────────┘
           │ REST API
┌──────────▼──────────┐
│  Phase II Backend   │
└─────────────────────┘
```

## Features
- Natural language todo management
- MCP tools for todo operations
- ChatKit conversational interface
- OpenAI Agents SDK integration
- Context-aware responses
- Multi-turn conversations

## Technology Stack
- MCP Server (Python/Node.js)
- OpenAI Agents SDK
- ChatKit UI
- FastMCP (Python) or MCP TypeScript SDK
- Phase II backend integration

## Prerequisites
- Phase II backend running
- OpenAI API key (or compatible)
- Claude Desktop or MCP-compatible client
- Python 3.11+ or Node.js 20+

## Project Structure
```
phase3-chatbot/
├── mcp-server/          # MCP server implementation
│   ├── src/
│   ├── tools/           # MCP tools
│   └── config/
├── chatbot-ui/          # ChatKit frontend
│   ├── src/
│   └── components/
├── agents/              # Agent configurations
├── tests/               # Tests
├── docs/                # Documentation
├── CLAUDE.md
└── README.md
```

## Installation

### 1. MCP Server Setup
```bash
cd mcp-server
pip install fastmcp httpx
# or
npm install @modelcontextprotocol/sdk
```

### 2. Configure Environment
```bash
cp .env.example .env
# Edit .env with:
# - TODO_API_URL
# - TODO_API_TOKEN
```

### 3. Run MCP Server
```bash
python -m mcp_server
# or
npm run start
```

### 4. Configure Claude Desktop
Add to `claude_desktop_config.json`:
```json
{
  "mcpServers": {
    "todo": {
      "command": "python",
      "args": ["-m", "mcp_server"],
      "env": {
        "TODO_API_URL": "http://localhost:8000",
        "TODO_API_TOKEN": "your-token"
      }
    }
  }
}
```

## MCP Tools Available
- `create_todo` - Create a new todo
- `list_todos` - List all todos
- `get_todo` - Get todo details
- `update_todo` - Update todo
- `complete_todo` - Mark as complete
- `delete_todo` - Delete todo

## Usage Examples

### Creating Todos
```
User: Create a todo to buy groceries
Assistant: I'll create that todo for you.
[Uses create_todo tool]
✓ Created todo "Buy groceries"
```

### Listing Todos
```
User: Show me my pending tasks
Assistant: Let me get your pending todos.
[Uses list_todos with completed=false]
You have 3 pending todos:
1. Buy groceries
2. Finish homework
3. Call dentist
```

### Completing Todos
```
User: Mark "Buy groceries" as done
Assistant: I'll mark that as complete.
[Uses complete_todo tool]
✓ Completed "Buy groceries"
```

## Specifications
Full specifications in:
- `../../specs/phases/phase3-chatbot/01-mcp-tools.md`
- `../../specs/phases/phase3-chatbot/02-chatbot-ui.md`
- `../../specs/phases/phase3-chatbot/03-agents-sdk.md`
- `../../specs/phases/phase3-chatbot/04-conversation-flow.md`

## Testing
```bash
# Test MCP tools
pytest

# Test with MCP inspector
mcp-inspector python -m mcp_server
```

## Phase III Submission
- **Deadline**: December 21, 2025
- **Demo Video**: 90 seconds showing chatbot interactions
- **Requirements**: See docs/submission-checklist.md

## Next Phases
- Phase IV: Kubernetes deployment
- Phase V: Cloud-native architecture

## License
MIT License
