# Agentic RAG tests

This folder contains pytest tests for the graph chains and node implementations.

## How it works

Tests exercise individual functions and model-backed chains, including generation, grading, retrieval, and web search. Run them from the repository root:

```powershell
uv run pytest langgraph-learning\agentic_rag_section16\graph\tests
```

## Key points

- Test each node independently before debugging the full graph.
- Some tests call external APIs and require valid environment variables.
- Mock external services for fast unit tests where possible.
- Add tests for no-document retrieval, no-relevant-document routing, and web-search fallback.
