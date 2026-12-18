# Agentic RAG chains

This folder contains LangChain runnable chains used by the Agentic RAG graph.

## How it works

Chains compose prompts and chat models. The generation chain creates an answer from context, while the retrieval grader creates structured relevance decisions.

## Files

- `generations.py`: answer-generation chain
- `retrieval_grader.py`: document relevance chain
- `schemas.py`: structured Pydantic grading output

## Concepts

### Runnable composition

The `|` operator passes output into the next runnable. A prompt becomes model input, and structured output becomes a validated Python object.

### Structured grading

The grader should return a simple binary relevance value. This keeps routing logic deterministic even though the underlying model output is probabilistic.
