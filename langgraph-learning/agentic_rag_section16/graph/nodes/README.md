# Agentic RAG nodes

This folder contains graph node functions that perform retrieval, grading, web search, and generation.

## How it works

Each node receives graph state, executes one action, and returns a dictionary that LangGraph merges into state.

## Nodes

- `retrieve.py`: selects documents from Chroma
- `grade_documents.py`: determines whether local documents are relevant
- `web_search.py`: gets fallback results from Tavily
- `generate.py`: produces the final answer

## Key concepts

- Node functions are the integration boundary between graph state and external systems.
- Keep I/O, prompts, and routing responsibilities visible.
- Return state updates explicitly so the graph is easy to trace.
- Log the selected route for debugging, but do not print credentials or sensitive source content unnecessarily.
