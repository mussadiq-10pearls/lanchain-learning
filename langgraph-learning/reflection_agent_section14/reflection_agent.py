from typing import TypedDict
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-4.1", temperature=0.7)

MAX_REVISIONS = 2


class Reflection(TypedDict):
    topic: str  # Original user's request
    draft: str  # initial LLM response
    critique: str  # Feedback on the draft
    revision: str  # Improved response
    revision_count: int  # maximum iterations


# Generate node
def generate(state: Reflection):
    # print("--- GENERATING DRAFT ---")
    response = llm.invoke(f"Write detailed explanation about: {state["topic"]}")
    # print(f"--- DRAFT GENERATED ---\n{response.content[:10]}...")
    return {"draft": response.content}


# Reflect Node
def reflect(state: Reflection):
    # print("--- REFLECTION STARTS ---")
    current_answer = state.get("revision") or state["draft"]
    response = llm.invoke(f"""
                            You are a critical reviewer.

                            Review the following response for:
                            - Accuracy
                            - Clarity
                            - Missing information
                            - Practical examples

                            Original topic:
                            {state['topic']}

                            Draft:
                            {current_answer}

                            Provide constructive feedback for improvement.
                          """)

    # print(f"--- REFLECTION DONE ---\n{response.content[:10]}...")
    return {"critique": response.content}


# Revision Node
def revise(state: Reflection):
    # print(f"--- REVISION START: revision number: {state['revision_count']} ---")
    current_answer = state.get("revision") or state["draft"]
    response = llm.invoke(f"""
        You are an expert writer.

        Improve the original draft using the reviewer's feedback.

        Original topic:
        {state['topic']}

        Original draft:
        {current_answer}

        Reviewer's feedback:
        {state['critique']}

        Produce the improved final response.
        """)

    # print(f"--- REVISION DONE ---\n{response.content[:10]}...")

    return {"revision": response.content, "revision_count": state["revision_count"] + 1}


def should_continue(state: Reflection):
    if state["revision_count"] >= MAX_REVISIONS:
        return END
    return "revise"


# Build the lang graph
builder = StateGraph(Reflection)

builder.add_node("generate", generate)
builder.add_node("reflect", reflect)
builder.add_node("revise", revise)

builder.add_edge(START, "generate")
builder.add_edge("generate", "reflect")

builder.add_conditional_edges(
    "reflect", should_continue, {"revise": "revise", END: END}
)

builder.add_edge("revise", "reflect")

# compile
graph = builder.compile()

if __name__ == "__main__":
    result: Reflection = graph.invoke(
        {"topic": "Explain how microservices works", "revision_count": 0}
    )

    print("=" * 100)
    print("\n\n\n --- initial draft ---")
    print(result["draft"])

    print("\n\n\n--- Critqiue ---")
    print(result["critique"])

    print("\n\n\n--- final revision ---")
    print(result["revision"])

    # stream printing
    # for event in graph.stream(
    #     {"topic": "Explain how langgraph works!", "revision_count": 0},
    #     stream_mode="updates",
    # ):
    #     print(event)

    print(graph.get_graph().draw_mermaid())
