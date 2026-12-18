# langchain_rag package

This package contains the importable Python namespace for the RAG project.

## How it works

The package is initialized through `__init__.py`. It currently has no learning implementation, while the executable RAG demonstrations remain at the parent project level.

## Key points

- Package code should be reusable and independent of current working directory assumptions.
- Prefer explicit paths or application configuration over hard-coded relative paths.
- Use this package for loaders, embeddings, retrievers, and RAG chains as the examples mature.
