# LangChain Course Examples

This folder contains introductory LangChain examples. The scripts demonstrate prompt composition, OpenAI and Ollama chat models, tool calling, agents, Tavily web search, LangSmith tracing, and basic Python package imports.

## How it works

Most scripts create an LLM or agent, prepare a prompt or message, invoke it, and print the result. The tool-calling example uses a manual message loop: the model asks for a tool, the application executes the tool, and it sends the tool result back to the model until a final answer is produced.

## What it demonstrates

| File | Purpose |
| --- | --- |
| `main.py` | Builds a prompt template and summarizes provided information with ChatOpenAI |
| `1_agent_loop_langchain_tool_calling.py` | Implements a manual shopping-agent loop with two tools |
| `search-tavily-client.py` | Uses a custom Tavily tool inside a LangChain agent |
| `search-tavily-search.py` | Uses the LangChain Tavily search tool |
| `test-module.py` | Imports and calls a function from `my_module` |
| `test.py` | Checks connectivity to the LangSmith API |

## Concepts

### PromptTemplate

`PromptTemplate` defines input placeholders and turns values into model input. It separates reusable instructions from dynamic data.

### Chat models

Chat models accept conversation messages and generate assistant responses. The examples use `ChatOpenAI` for hosted models and `ChatOllama` or `init_chat_model("ollama:...")` for local Ollama models.

### Tools

The `@tool` decorator exposes a Python function to an LLM. The function name and docstring help the model understand when to use it. Tool arguments should be validated or constrained by types and application logic.

### Tool-call loop

The agent loop has these stages:

1. Send system instructions and the user question.
2. Invoke the model with a list of available tools.
3. Detect whether the response contains a tool call.
4. Look up the tool and execute it with the model-provided arguments.
5. Append the assistant tool-call message and `ToolMessage` observation.
6. Repeat until the model returns a final answer or the iteration limit is reached.

### LangSmith tracing

`@traceable` marks a Python function for LangSmith tracing. Traces show the function input, output, timing, and nested operations when tracing is configured.

## Run examples

From the repository root:

```powershell
uv run python langchain-course\main.py
uv run python langchain-course\1_agent_loop_langchain_tool_calling.py
uv run python langchain-course\search-tavily-search.py
uv run python langchain-course\test-module.py
```

## Key points

- Use Ollama when a local model is available; hosted OpenAI examples require `OPENAI_API_KEY`.
- Never rely on model guesses for authoritative values; retrieve them through tools.
- Add a maximum iteration count to every tool loop.
- Validate unknown tool names and tool arguments.
- Use one tool call at a time when teaching the loop; production agents may support parallel calls.
- A traceable function only provides observability; it does not add authorization or safety.