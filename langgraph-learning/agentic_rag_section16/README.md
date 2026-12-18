# Agentic RAG - Section 16

This module combines PDF ingestion, Chroma retrieval, document relevance grading, web-search fallback, and answer generation in a LangGraph workflow.

## How it works

```text
START
  -> retrieve local documents
  -> grade document relevance
  -> relevant documents -> generate
  -> no relevant document -> Tavily search -> generate
  -> END
```

## What it does

It accepts a question, retrieves PDF chunks from Chroma, grades whether the chunks answer the question, chooses web search if local evidence is insufficient, and produces a final answer.

Run it from the repository root:

```powershell
uv run python langgraph-learning\agentic_rag_section16\main.py
```

## PDF ingestion

`ingestion.py` loads PDF files from `data/`:

1. Reads every PDF with `pypdf`.
2. Creates a LangChain `Document` for each non-empty page.
3. Splits pages into 1,000-character chunks with 100-character overlap.
4. Embeds chunks with `text-embedding-3-small`.
5. Stores them in a persistent Chroma collection named `agentic_rag`.

Use the ingestion function from the repository root:

```powershell
uv run python -c "from langgraph-learning.agentic_rag_section16.ingestion import ingest_documents"
```

The module name contains a hyphen, so prefer running or adapting it from a directory-insensitive entry script. `ingestion.py` can also be imported or run with a repository-context adjustment.

## Graph state

`GraphState` contains:

- `question`: the user's question
- `documents`: retrieved LangChain documents
- `generation`: the generated answer
- `web_search`: whether local retrieval was insufficient

## Key files

- `graph/graph.py`: node registration and conditional routing
- `graph/state.py`: shared state schema
- `graph/chains/`: generation and grading chains
- `graph/nodes/`: retrieval, grading, search, and generation actions
- `graph/tests/`: unit tests for nodes and chains
- `ingestion.py`: PDF loading and Chroma setup
- `main.py`: interactive entry point
- `save_graph.py`: graph visualization export

## Concepts

### Agentic RAG

Agentic RAG gives the application decisions beyond a fixed retrieve-then-generate pipeline. Here, document grading determines whether web search is needed.

### Relevance grading

A structured LLM chain labels retrieved documents as relevant or irrelevant. The system routes to web search when no local document passes the grade.

### Grounded generation

The generation prompt expects context and asks the model to answer from it. It should avoid inventing facts when retrieved context is incomplete.

### Conditional routing

The `decide_to_generate` function reads the `web_search` flag set during grading. This makes the graph's fallback behavior explicit and observable.

## Key points

- Keep PDF source pages and metadata so answers can be traced.
- Tune chunk size and overlap for the source document's structure.
- Retrieve more candidates than needed for grading; reject weak candidates.
- Web search is a fallback, not a replacement for a well-maintained local index.
- A persisted Chroma database may contain stale data after source documents change.
