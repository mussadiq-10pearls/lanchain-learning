# Agentic RAG graph

This package contains the LangGraph workflow, state schema, chains, nodes, and tests for Agentic RAG.

## How it works

The workflow starts at `retrieve`, continues through document grading, conditionally enters web search, and finishes by generating an answer.

```text
retrieve -> grade_documents -> generate
                            -> web_search -> generate
```

## Structure

- `graph.py`: defines nodes and edges
- `state.py`: defines the state dictionary
- `chains/`: prompt/model chains
- `nodes/`: graph node implementations
- `tests/`: behavior tests

## Key concepts

- Nodes receive state and return partial state updates.
- Conditional edges inspect state and choose a named route.
- Chains isolate model and parsing behavior from graph routing.
- Tests should verify routing and document transformations, not just model success.
