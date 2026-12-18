# Reflection Agent - Section 14

This module demonstrates a basic generate-reflect-revise loop.

## How it works

The graph starts by generating a draft. It then uses a critique prompt to review the latest answer and revises the answer using that feedback. Reflection and revision repeat until a maximum revision count is reached.

```text
START -> generate -> reflect -> revise -> reflect -> END
                              ^             |
                              +-------------+
```

## What it does

The default script asks the model to explain microservices. It prints the original draft, critique, and final revision.

```powershell
uv run python langgraph-learning\reflection_agent_section14\main.py
```

## Concepts

### Typed state

`Reflection` is a `TypedDict` containing the topic, draft, critique, revision, and revision count. LangGraph merges node return dictionaries into this shared state.

### Reflection

Reflection uses the model as a critic. It checks accuracy, clarity, missing information, and practical examples rather than regenerating the answer directly.

### Revision

Revision sends the original draft and critic feedback back to the model so it can produce an improved answer.

### Conditional edge

The `should_continue` function routes back to revision while the revision count is below `MAX_REVISIONS`; otherwise it routes to `END`.

## Key points

- The loop has a fixed stopping boundary, preventing unbounded model calls.
- The current implementation uses two revisions.
- It uses `revision` for later answers and falls back to `draft` before the first revision.
- Reflection quality depends on detailed and specific critique prompts.