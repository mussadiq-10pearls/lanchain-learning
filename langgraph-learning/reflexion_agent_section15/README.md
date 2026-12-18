# Reflexion Agent - Section 15

This module demonstrates research-assisted self-reflection. It creates a structured initial answer, identifies weaknesses, searches for supporting information, and revises the answer.

## How it works

```text
START -> draft -> research -> revisor
                         ^         |
                         +---------+
                         | at revision limit
                         v
                        END
```

1. `draft` generates an answer, reflection, and search queries.
2. `research` runs every search query through Tavily.
3. `revisor` combines the previous answer context, reflection, and search results.
4. Conditional routing continues until `MAX_REVISION` is reached.

## What it does

The default script answers "What are the main benefits of using LangGraph?" and prints the graph structure.

```powershell
uv run python langgraph-learning\reflexion_agent_section15\reflexion_agent.py
```

## Key files

- `reflexion_agent.py` defines nodes and graph routing.
- `chains.py` connects prompts to structured model output.
- `prompts.py` tells the model how to draft and revise.
- `schemas.py` defines Pydantic result types.
- `state.py` defines message and revision state.
- `tools.py` creates the Tavily search tool.

## Concepts

### Structured output

Pydantic models require the model to return fields rather than an arbitrary string. `AnswerQuestion` defines the answer, critique, and search queries; `ReviseAnswer` defines an updated answer and reflection.

### Message aggregation

`Annotated[list[BaseMessage], add_messages]` tells LangGraph to append messages as nodes produce them instead of replacing the entire message list.

### External research

Tavily performs web searches. The returned text is added to message state so the revision prompt can use it as external evidence.

### Reflexion versus reflection

Both use critique and revision, but reflexion also produces concrete search queries and uses external results to improve the next answer.

## Key points

- Search queries should identify missing evidence, not merely repeat the original question.
- `HumanMessage` objects carry tool/research observations into the revision chain.
- Structured output reduces parsing code but model/tool compatibility still matters.
- Two revisions is a small but practical demo limit.
