# RAG source package

This folder is a Python package area for the LangChain RAG project.

## How it works

`langchain_rag/__init__.py` currently provides package initialization. Reusable RAG functions or classes can be added here and imported without depending on script filenames.

## Key points

- `src/` keeps reusable package code separate from executable demonstrations.
- As the project grows, move loaders, splitters, stores, and chains into named modules.
- Add tests for retrieval behavior and prompt grounding as package code becomes stable.
