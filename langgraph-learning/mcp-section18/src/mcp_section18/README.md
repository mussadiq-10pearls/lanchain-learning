# MCP employee package

This package contains an MCP server and a LangChain MCP client.

## How it works

`main.py` creates an MCP server with employee tools, a resource, and a prompt. `client.py` starts that server through stdio, discovers its tools, and gives them to a LangChain agent.

## Concepts

### MCP

Model Context Protocol standardizes how models and applications discover tools and contextual resources. The server owns data and actions; the client discovers capabilities and invokes them.

### Tool

`@mcp.tool()` exposes a Python function to MCP clients. Tools perform actions or retrieve data. Arguments and return values should be explicit and serializable.

### Resource

`employee_directory` uses `employees://directory` as a URI. Resources expose read-only context that clients can discover without invoking an action.

### Prompt

The prompt decorator provides a reusable prompt template. `summarize_employee(employee_id)` asks the client to generate a summary prompt for one employee.

### stdio transport

The server runs with `transport="stdio"`, exchanging MCP messages through standard input and output.

## Run

Start the client:

```powershell
uv run python langgraph-learning\mcp-section18\src\mcp_section18\client.py
```

The client starts `main.py` as the MCP server process.
