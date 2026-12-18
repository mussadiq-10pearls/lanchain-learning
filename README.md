# Learning LangChain

This repository contains hands-on learning projects for building applications with LangChain and LangGraph. It progresses from basic prompt templates and tool calling to embeddings, vector retrieval, agent loops, reflection, agentic RAG, and Model Context Protocol (MCP) integrations.

The repository is primarily a collection of independent examples rather than one deployable application. Each module has its own scripts and README, and some examples require external API keys or local services.

## Learning areas

| Module | What you will learn |
| --- | --- |
| [`langchain-course/`](langchain-course/) | Prompt templates, chat models, tool calling, agents, Tavily search, and Python modules |
| [`langchain-rag/`](langchain-rag/) | Documents, chunking, embeddings, similarity search, vector stores, retrievers, and RAG chains |
| [`langgraph-learning/`](langgraph-learning/) | Stateful graph workflows, ReAct agents, reflection loops, research reflexion, agentic RAG, and MCP |

## Repository structure

```text
learning-langchain/
|-- langchain-course/                 # Core LangChain and agent examples
|-- langchain-rag/                    # RAG and vector-search examples
|-- langgraph-learning/               # LangGraph workflows and agent patterns
|-- requirements.txt                  # Shared Python dependencies
|-- pyproject.toml                    # uv workspace configuration
|-- uv.lock                           # Locked dependencies
`-- .env.example                      # Example environment variables
```

## Concepts

### LangChain

LangChain provides building blocks for LLM applications:

- **Models** generate text or structured output.
- **Prompts** turn variables and instructions into model input.
- **Messages** represent system, user, assistant, and tool communication.
- **Tools** expose Python functions that an agent can decide to call.
- **Chains** compose prompts, models, parsers, and data transformations with the runnable pipeline operator (`|`).
- **Documents** carry text plus metadata.
- **Retrievers** find relevant documents for a question.

### LangGraph

LangGraph describes an application as a graph of nodes and edges. A node performs an action or calls an LLM, state is passed between nodes, and conditional edges choose the next step. This makes workflows with loops, retries, routing, and explicit stopping conditions easier to inspect and test.

### RAG

Retrieval-Augmented Generation (RAG) grounds a model in external information:

1. Load source documents.
2. Split them into chunks.
3. Convert chunks to embeddings.
4. Store embeddings in a vector database.
5. Retrieve relevant chunks for a question.
6. Add the retrieved context to a prompt.
7. Generate an answer from that context.

### Agents and tool calling

An agent lets a model select tools instead of following one fixed function call. The model produces tool calls, the application executes them, and tool results are added to the conversation. The loop continues until the model has enough information or a revision/iteration limit is reached.

## Requirements

- Python 3.13 or newer
- [uv](https://docs.astral.sh/uv/) for workspace setup
- API keys for the providers used by a particular example
- Ollama for examples that use local models
- Pinecone credentials for the Pinecone demo
- Tavily credentials for web-search examples

Copy the environment template and add only the variables needed by the example:

```powershell
Copy-Item .env.example .env
```

Typical variables include `OPENAI_API_KEY`, `TAVILY_API_KEY`, `PINECONE_API_KEY`, and `PINECONE_INDEX`. The `.env` file and credentials must not be committed.

## Setup

From the repository root:

```powershell
uv sync
```

Activate the environment if needed:

```powershell
.venv\Scripts\Activate.ps1
```

Run examples by absolute or relative path, for example:

```powershell
uv run python langchain-course\main.py
uv run python langchain-rag\rag_chain_demo.py
uv run python langgraph-learning\main.py
```

Working-directory-sensitive scripts may expect you to run them from the folder containing their `Documents/` or `data/` directory. Module READMEs call out each requirement.

## Key points

- Keep API keys in environment variables or `.env`, never in source code.
- Embeddings represent text as vectors whose distance or similarity indicates semantic closeness.
- Chunk size and overlap are tradeoffs: smaller chunks are precise, while overlapping chunks preserve context.
- Metadata enables filtering and source attribution.
- Retriever quality is as important as generation quality.
- Agent loops need iteration limits and tool validation.
- Graph state should contain only data needed by nodes and routing.
- Generated vector databases and `.venv` directories are local runtime state, not source examples.

## Suggested learning order

1. Start with [`langchain-course/`](langchain-course/) for prompts, chat models, tools, and agents.
2. Continue with [`langchain-rag/`](langchain-rag/) for documents and retrieval.
3. Move to [`langgraph-learning/`](langgraph-learning/) for stateful workflows and advanced agent patterns.