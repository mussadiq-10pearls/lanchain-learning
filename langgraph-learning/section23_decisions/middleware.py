from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.agents.middleware import (
    ModelChoice,
    ModelRouterMiddleware,
)
from langchain_openai.decisions import OpenAIClassifier

load_dotenv()

router = ModelRouterMiddleware(
    classifier=OpenAIClassifier(model="gpt-6-luna"),
    choices={
        "fast": ModelChoice(
            model="openai:gpt-6-luna",
            criteria=(
                "Simple questions, direct lookups, "
                "summaries and straightforward tasks."
            ),
        ),
        "powerful": ModelChoice(
            model="openai:gpt-6.1-sol",
            criteria=(
                "Complex reasoning, architecture, " "debugging and multi-step problems."
            ),
        ),
    },
    instructions=(
        "Choose the least costly model capable of " "completing the task accurately."
    ),
)

agent = create_agent(
    model="openai:gpt-6-luna",  # default model for the agent
    tools=[],
    middleware=[router],  # choose which model to use based on the task
)

powerful_prompt = {
    "messages": [
        {
            "role": "user",
            "content": """
            Design a scalable microservices architecture for an
            e-commerce platform handling 1 million daily users.

            Explain service boundaries, database choices, event-driven
            communication, caching, failure handling, and deployment
            strategy. Discuss trade-offs between the design options.
            """,
        }
    ]
}

fast_prompt = {
    "messages": [
        {
            "role": "user",
            "content": """
            Summarize the key points of the article on microservices
            architecture and its benefits for scalability and
            maintainability.
            """,
        }
    ]
}

# change to powerful_prompt to see the model selection change
result = agent.invoke(fast_prompt)

print("Selected route:", result["model_route"].choice)
print("Response:", result["messages"][-1].content)
