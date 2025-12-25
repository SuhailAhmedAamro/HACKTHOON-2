# Phase III: MCP Server Tools

## Overview
Model Context Protocol (MCP) server providing todo management tools for AI assistants.

## MCP Server Architecture
```
┌─────────────────────┐
│   Claude Desktop    │
│   (or any MCP client)│
└──────────┬──────────┘
           │ MCP Protocol
┌──────────▼──────────┐
│   MCP Todo Server   │
│   (Python/Node.js)  │
└──────────┬──────────┘
           │ REST API
┌──────────▼──────────┐
│   Phase II Backend  │
└─────────────────────┘
```

## MCP Tools

### 1. create_todo
**Description**: Create a new todo item

**Parameters**:
```json
{
  "title": "string (required)",
  "description": "string (optional)"
}
```

**Returns**:
```json
{
  "id": "uuid",
  "title": "string",
  "description": "string",
  "completed": false,
  "createdAt": "timestamp"
}
```

### 2. list_todos
**Description**: List all todos with optional filtering

**Parameters**:
```json
{
  "completed": "boolean (optional)",
  "limit": "number (optional, default 10)"
}
```

**Returns**:
```json
{
  "todos": [],
  "total": 0
}
```

### 3. get_todo
**Description**: Get a specific todo by ID

**Parameters**:
```json
{
  "id": "string (required)"
}
```

**Returns**: Todo object

### 4. update_todo
**Description**: Update a todo's details

**Parameters**:
```json
{
  "id": "string (required)",
  "title": "string (optional)",
  "description": "string (optional)"
}
```

**Returns**: Updated todo object

### 5. complete_todo
**Description**: Mark a todo as completed

**Parameters**:
```json
{
  "id": "string (required)"
}
```

**Returns**: Updated todo with completed=true

### 6. delete_todo
**Description**: Delete a todo

**Parameters**:
```json
{
  "id": "string (required)"
}
```

**Returns**:
```json
{
  "success": true,
  "message": "Todo deleted"
}
```

## MCP Server Implementation

### Python Example (using FastMCP)
```python
from fastmcp import FastMCP
import httpx

mcp = FastMCP("Todo Manager")

API_BASE = "http://localhost:8000"
API_TOKEN = "user-token"  # From config

@mcp.tool()
async def create_todo(title: str, description: str = "") -> dict:
    """Create a new todo item"""
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{API_BASE}/api/todos",
            json={"title": title, "description": description},
            headers={"Authorization": f"Bearer {API_TOKEN}"}
        )
        response.raise_for_status()
        return response.json()

@mcp.tool()
async def list_todos(completed: bool | None = None, limit: int = 10) -> dict:
    """List all todos"""
    params = {"limit": limit}
    if completed is not None:
        params["completed"] = completed

    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{API_BASE}/api/todos",
            params=params,
            headers={"Authorization": f"Bearer {API_TOKEN}"}
        )
        response.raise_for_status()
        return response.json()

@mcp.tool()
async def complete_todo(id: str) -> dict:
    """Mark todo as completed"""
    async with httpx.AsyncClient() as client:
        response = await client.patch(
            f"{API_BASE}/api/todos/{id}/complete",
            headers={"Authorization": f"Bearer {API_TOKEN}"}
        )
        response.raise_for_status()
        return response.json()

@mcp.tool()
async def delete_todo(id: str) -> dict:
    """Delete a todo"""
    async with httpx.AsyncClient() as client:
        response = await client.delete(
            f"{API_BASE}/api/todos/{id}",
            headers={"Authorization": f"Bearer {API_TOKEN}"}
        )
        return {"success": True, "message": "Todo deleted"}
```

## Configuration

### MCP Server Config (claude_desktop_config.json)
```json
{
  "mcpServers": {
    "todo": {
      "command": "python",
      "args": ["-m", "todo_mcp"],
      "env": {
        "TODO_API_URL": "http://localhost:8000",
        "TODO_API_TOKEN": "your-jwt-token"
      }
    }
  }
}
```

### Environment Variables
```bash
TODO_API_URL=http://localhost:8000
TODO_API_TOKEN=your-jwt-token-here
```

## Error Handling
```python
@mcp.tool()
async def create_todo(title: str, description: str = "") -> dict:
    try:
        # API call
        pass
    except httpx.HTTPStatusError as e:
        if e.response.status_code == 401:
            return {"error": "Authentication failed"}
        elif e.response.status_code == 400:
            return {"error": "Invalid input"}
        else:
            return {"error": f"API error: {e}"}
    except Exception as e:
        return {"error": f"Unexpected error: {e}"}
```

## Testing MCP Tools

### Manual Testing
```bash
# Install MCP inspector
npm install -g @modelcontextprotocol/inspector

# Run server with inspector
mcp-inspector python -m todo_mcp
```

### Unit Tests
```python
import pytest
from todo_mcp import create_todo, list_todos

@pytest.mark.asyncio
async def test_create_todo():
    result = await create_todo("Test todo")
    assert "id" in result
    assert result["title"] == "Test todo"

@pytest.mark.asyncio
async def test_list_todos():
    result = await list_todos(limit=5)
    assert "todos" in result
    assert len(result["todos"]) <= 5
```

## Deployment
- Package as Python module
- Distribute via PyPI or private registry
- Configure in Claude Desktop or other MCP clients

## Documentation
- Include tool descriptions for AI context
- Provide usage examples
- Document error responses
- Include authentication setup guide

## Success Criteria
- All 6 tools implemented
- MCP server runs without errors
- Tools integrate with Phase II API
- Proper error handling
- Configuration documented
- Tests passing
- Works in Claude Desktop
