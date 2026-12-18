# RAG learning notes

This folder contains a minimal example for learning the LangChain `Document` object.

## How it works

`simple-document.py` creates a document with policy text and metadata, then prints both fields. It demonstrates that source content and attributes are stored together.

## Concepts

- `page_content` holds the text passed into embedding and retrieval pipelines.
- `metadata` stores attributes such as source name, category, and department.
- Metadata is commonly used for filtering, traceability, and citations.
