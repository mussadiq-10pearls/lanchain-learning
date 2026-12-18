# MCP source tree

This folder contains the Python source package layout for the MCP lesson.

## How it works

The installable package is under `mcp_section18/`. Running `main.py` starts the MCP server; `client.py` connects to it through MCPAdapter and asks a LangChain agent to use the exposed tools.
