from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.agents.middleware import (
    ModelChoice,
    ModelRouterMiddleware,
)
from langchain_typesafe import TypeSafeClassifier

load_dotenv()

# Local Ollama decision model
classifier = TypeSafeClassifier(
    model="tev1",
    base_url="http://localhost:11434",
    api_key="ollama",
    timeout=120,
)

router = ModelRouterMiddleware(
    classifier=classifier,
    choices={
        "fast": ModelChoice(
            model="openai:gpt-6-luna",
            criteria="Simple questions, lookups and summaries.",
        ),
        "powerful": ModelChoice(
            model="openai:gpt-6.1-sol",
            criteria="Complex reasoning, architecture and debugging.",
        ),
    },
    instructions="Choose the least costly model capable of handling the task.",
)

agent = create_agent(
    model="openai:gpt-6-luna",
    tools=[],
    middleware=[router],
)

result = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "what is 2+2?",
            }
        ]
    }
)

print("Selected route:", result["model_route"].choice)
print("Response:", result["messages"][-1].content)
