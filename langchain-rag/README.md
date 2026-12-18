# LangChain RAG Examples

This folder demonstrates the core building blocks of Retrieval-Augmented Generation (RAG) using LangChain, OpenAI embeddings, in-memory vector stores, Pinecone, document splitters, retrievers, and a runnable RAG chain.

## How it works

The examples load `Documents/company-policy.txt`, convert it into a `Document`, split it into overlapping chunks, embed those chunks, store or search them by semantic similarity, and either print retrieved context or send it to a chat model.

```text
Text file -> Document -> overlapping chunks -> embeddings
          -> vector store -> semantic query -> relevant context
          -> prompt + LLM -> answer
```

## Files

| File | Purpose |
| --- | --- |
| `learning-notes/simple-document.py` | Creates a `Document` and shows metadata |
| `embedding-demo.py` | Generates an embedding vector for text |
| `vector_store_demo.py` | Builds an in-memory store and runs similarity search |
| `vector_store_retreiver.py` | Adds a retriever and metadata filtering |
| `rag_chain_demo.py` | Builds a complete prompt/retriever/LLM chain |
| `pinecone-demo.py` | Uploads policy chunks to Pinecone |

## Concepts

### Document

`Document` combines `page_content` with `metadata`. Metadata may store a source path, file type, department, page number, or other filtering information.

### Text splitting

Large documents are split into chunks so that retrieval returns focused context. `chunk_size` controls chunk length and `chunk_overlap` preserves information near boundaries.

### Embeddings

An embedding is a numeric vector representing text semantics. Similar texts generally have vectors that are close by cosine similarity or another vector-distance metric.

### Vector stores

`InMemoryVectorStore` keeps vectors in process for small experiments. Pinecone stores and searches vectors in a hosted service. Both are queried by semantic similarity.

### Retriever

A retriever wraps vector search and exposes a standard `invoke(query)` interface. It can apply `k` and metadata filters.

### RAG chain

The runnable chain:

1. Passes the question unchanged.
2. Uses the retriever to select documents.
3. Formats document text into one context string.
4. Inserts context and question into a prompt.
5. Sends the prompt to ChatOpenAI.
6. Parses the model response to text.

## Run the examples

Run from this folder so relative `Documents/company-policy.txt` paths resolve correctly:

```powershell
cd langchain-rag
..\.venv\Scripts\python.exe embedding-demo.py
..\.venv\Scripts\python.exe vector_store_demo.py
..\.venv\Scripts\python.exe vector_store_retreiver.py
..\.venv\Scripts\python.exe rag_chain_demo.py
```

The Pinecone script additionally requires `PINECONE_API_KEY`, `PINECONE_INDEX`, and a preconfigured index:

```powershell
..\.venv\Scripts\python.exe pinecone-demo.py
```

## Key points

- Retrieval quality depends on source text, chunking, embedding model, query, and `k`.
- Prompt the model to answer only from context and disclose insufficient context.
- Metadata filtering narrows results but can exclude relevant documents if rules are too strict.
- An in-memory store is recreated for each process.
- Persisted external stores need stable IDs or duplicate documents may be added again.
- Do not store API keys or certificate paths in committed source; use environment configuration.