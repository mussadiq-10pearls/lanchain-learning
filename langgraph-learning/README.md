# LangGraph Learning

This repository is a collection of LangGraph and LangChain experiments organized as a series of progressively more complete agent patterns. It includes a ReAct-style tool-calling agent, a generate/reflect/revise loop, a research-oriented reflexion agent, and an agentic RAG system with retrieval grading and web-search fallback.

The projects are primarily learning examples rather than a single deployable application. Each sub-project can be explored independently, although they share the same Python dependencies and environment variables.

## Projects

| Project | Pattern | Main idea |
| --- | --- | --- |
| Root ReAct demo | Tool-calling ReAct loop | The model reasons, calls tools, and returns to the reasoning node until no tool call remains |
| `reflection_agent_section14/` | Reflection | A draft is critiqued and revised up to a fixed revision limit |
| `reflexion_agent_section15/` | Research reflexion | Structured answers are reflected on, researched with Tavily, and revised |
| `agentic_rag_section16/` | Agentic RAG | PDFs are retrieved from Chroma, graded for relevance, and supplemented with web search |
| `mcp-section18/` | MCP | An MCP server exposes employee tools, resources, and prompts to a LangChain agent |

## Repository layout

```text
langgraph-learning/
|-- main.py                         # Root ReAct LangGraph demo
|-- nodes.py                       # ReAct reasoning and tool nodes
|-- react.py                       # Tool definitions and bound chat model
|-- flow.png                       # Saved ReAct graph visualization
|-- pyproject.toml                 # Workspace dependency configuration
|-- uv.lock                        # Reproducible uv dependency lock
|-- reflection_agent_section14/
|-- reflexion_agent_section15/
|-- agentic_rag_section16/
|   |-- ingestion.py               # PDF loading and Chroma ingestion
|   |-- main.py                    # Interactive agentic RAG entry point
|   |-- save_graph.py              # Exports the RAG graph as Mermaid PNG
|   |-- graph/
|   |   |-- graph.py               # Graph nodes and routing
|   |   |-- state.py               # Shared RAG state
|   |   |-- chains/                # Generation and retrieval-grading chains
|   |   `-- nodes/                 # Retrieve, grade, web-search, and generate nodes
|   `-- data/                      # PDF documents used for ingestion
`-- chroma_db/                     # Persisted Chroma vector database
```

## Requirements

- Python 3.13 or newer
- [uv](https://docs.astral.sh/uv/) for the recommended setup
- An OpenAI API key
- A Tavily API key for the examples that use web search

Create a `.env` file in the repository root:

```dotenv
OPENAI_API_KEY=your-openai-api-key
TAVILY_API_KEY=your-tavily-api-key
```

Do not commit the `.env` file or real API credentials.

## Setup

Install the workspace dependencies with uv:

```powershell
uv sync
```

You can activate the environment manually when needed:

```powershell
.venv\Scripts\Activate.ps1
```

## Root ReAct demo

The root project demonstrates a ReAct loop: the model can decide to call a tool, the `ToolNode` executes it, and the graph sends the result back to the reasoning node.

The available tools are:

- Tavily search for current information
- `triple`, a simple example tool that multiplies a number by three

The graph starts at `agent_reason`, calls the `act` node when tool calls are present, and loops back to `agent_reason`. It ends when the latest model message contains no tool calls.

Run it from the repository root:

```powershell
uv run python main.py
```

The script asks for no prompt by default; it invokes the graph with the example question:

```text
What is the temperature in Tokyo? List it and then triple it
```

The graph visualization is saved as `flow.png`.

Key files:

- `main.py` builds and compiles the graph
- `nodes.py` implements model reasoning and the tool node
- `react.py` defines tools and the tool-bound OpenAI chat model

## Reflection agent - Section 14

`reflection_agent_section14/` demonstrates a straightforward content-improvement loop.

The graph has three nodes:

1. `generate` creates an initial draft.
2. `reflect` acts as a critic and checks accuracy, clarity, missing information, and practical examples.
3. `revise` improves the draft using the critique.

The graph returns to reflection after each revision. It stops after `MAX_REVISIONS` revisions, currently set to two.

Run it:

```powershell
uv run python reflection_agent_section14/main.py
```

The default topic is the explanation of microservices. The script prints the initial draft, critique, and final revision.

Key file:

- `reflection_agent_section14/reflection_agent.py` contains the state, prompts, graph nodes, routing, and entry point

## Reflexion agent - Section 15

`reflexion_agent_section15/` is a more structured research and revision workflow.

It uses Pydantic models to require a structured answer containing:

- The draft or revised answer
- A reflection identifying weaknesses
- Search queries that may improve the answer

The graph flow is:

```text
START -> draft -> research -> revisor -> research or END
```

For each revision cycle:

1. `draft` generates an initial answer and suggested search queries.
2. `research` uses Tavily for every suggested query.
3. `revisor` combines the previous answer, reflection, and research results to produce an improved answer.
4. Routing stops after two revisions or continues with more research.

Run it:

```powershell
uv run python reflexion_agent_section15/reflexion_agent.py
```

The script prints the Mermaid graph structure. Its default question asks about the benefits of LangGraph.

Key files:

- `reflexion_agent_section15/reflexion_agent.py` defines nodes and routing
- `reflexion_agent_section15/chains.py` builds structured responder and revisor chains
- `reflexion_agent_section15/prompts.py` contains system prompts
- `reflexion_agent_section15/schemas.py` defines the structured Pydantic responses
- `reflexion_agent_section15/state.py` defines the graph state
- `reflexion_agent_section15/tools.py` defines the Tavily search tool

## Agentic RAG - Section 16

`agentic_rag_section16/` implements a retrieval-augmented generation workflow with an explicit relevance check and fallback to web search.

### How it works

```text
START
  -> retrieve documents from Chroma
  -> grade each document for relevance
  -> generate from relevant local documents
       OR
       web search -> generate from search results
  -> END
```

The graph state contains:

- The user's question
- Retrieved documents
- The generated answer
- Whether web search is needed

PDF ingestion:

1. `ingestion.py` discovers PDF files under `agentic_rag_section16/data/`.
2. Page text is extracted with `pypdf`.
3. Text is split into chunks of roughly 1,000 characters with 100-character overlap.
4. OpenAI embeddings are created.
5. Chunks are stored in a persistent Chroma collection named `agentic_rag`.

Retrieval and generation:

- The retriever fetches the most relevant chunks.
- `retrieval_grader` uses a structured LLM output to mark each chunk as relevant or irrelevant.
- If no retrieved document is relevant, the graph routes to Tavily web search.
- The generation chain answers strictly from the available context and states when context is insufficient.

### Initialize the vector database

The PDF data directory is `agentic_rag_section16/data/`. Create or refresh the Chroma index from the repository root with:

```powershell
uv run python -c "from agentic_rag_section16.ingestion import ingest_documents; ingest_documents('agentic_rag_section16/data')"
```

Running `agentic_rag_section16/ingestion.py` directly currently opens the existing index and performs a sample retrieval; the PDF ingestion call is available as `ingest_documents(directory)`.

The repository includes a populated Chroma database under `chroma_db/`. If you replace or add PDFs, ingest them again so the retriever uses the latest documents.

### Run Agentic RAG

```powershell
uv run python agentic_rag_section16/main.py
```

Enter a question at the prompt. The graph prints routing progress and the final answer.

### Visualize the RAG graph

```powershell
uv run python agentic_rag_section16/save_graph.py
```

This writes `agentic_rag_section16/agentic_rag_graph.png`.

Key files:

- `agentic_rag_section16/ingestion.py` loads PDFs and creates Chroma embeddings
- `agentic_rag_section16/main.py` exposes the interactive entry point
- `agentic_rag_section16/graph/graph.py` defines state transitions and conditional routing
- `agentic_rag_section16/graph/state.py` defines the RAG state schema
- `agentic_rag_section16/graph/chains/` contains generation and document-grading chains
- `agentic_rag_section16/graph/nodes/` contains retrieve, grade, search, and generate implementations
- `agentic_rag_section16/graph/tests/` contains unit tests for the RAG chains and nodes

## Tests

The Agentic RAG project includes pytest tests for individual graph nodes and chains.

Run them from the repository root:

```powershell
uv run pytest agentic_rag_section16/graph/tests
```

The tests require valid API credentials because some tests exercise LangChain models and tools.

## Important implementation details

- LangGraph model state is passed through typed state dictionaries or `MessagesState`.
- Conditional edges decide whether to continue reasoning, revise, retrieve, search the web, or finish.
- The examples use `ChatOpenAI`; model names and temperatures differ by lesson.
- Tavily is used by the ReAct, reflexion, and Agentic RAG examples.
- Chroma data is persisted locally, so clearing `chroma_db/` removes the local retrieval index.

## Troubleshooting

### API key errors

Confirm that `.env` is in the repository root and contains valid `OPENAI_API_KEY` and `TAVILY_API_KEY` values.

### Empty or stale RAG results

Verify that PDFs exist in `agentic_rag_section16/data/`, run `ingestion.py`, and ensure the process is running with the repository root as the working directory.

### Import errors

Resynchronize dependencies:

```powershell
uv sync
```

### Graph image or Mermaid errors

Graph visualization requires Mermaid rendering support. Retry the visualization command with a working network connection and valid model API configuration.