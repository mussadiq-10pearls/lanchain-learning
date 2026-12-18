# MCP Section - Section 18

This module demonstrates Model Context Protocol (MCP) integration with LangChain.

## How it works

The MCP server in `src/mcp_section18/main.py` exposes employee tools, a resource, and a prompt. The client in `src/mcp_section18/client.py` starts the server using stdio, discovers the available tools, and gives them to a ChatOpenAI agent.

```text
LangChain agent -> MCP adapter -> MCP server (stdio)
                               -> employee tools
                               -> employee resource
                               -> employee prompt
```

## What it does

- Lists all sample employees
- Finds an employee by ID
- Provides an employee-directory resource
- Provides a prompt template for employee summaries
- Allows a LangChain agent to answer employee questions using those tools

## Concepts

### MCP server

An MCP server is a capability provider. The server defines tools and resources that clients may discover and invoke.

### MCP client

The LangChain MCP adapter starts or connects to the server and converts exposed MCP tools into tools the agent can use.

### stdio transport

With stdio transport, the client and server communicate over process input and output. This is a good local integration pattern but not a networked service.

### Tools, resources, and prompts

- Tools perform operations or retrieve live data.
- Resources provide contextual content under a URI.
- Prompts are reusable prompt templates.

## Run

From the repository root:

```powershell
uv run python langgraph-learning\mcp-section18\src\mcp_section18\client.py
```

The client loads environment variables and uses `ChatOpenAI(model="gpt-4.1-mini")`, so `OPENAI_API_KEY` must be set.