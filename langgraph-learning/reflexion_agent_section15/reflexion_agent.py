from chains import responder_chain, revisor_chain
from langchain_core.messages import AIMessage, HumanMessage
from langgraph.graph import END, START, StateGraph
from schemas import ReviseAnswer
from state import ReflexionState
from tools import tavily_search

MAX_REVISION = 2


def draft(state: ReflexionState):
    print("--- GENERATING INITIAL RESPONSE ---")

    response = responder_chain.invoke({"messages": state["messages"]})

    return {
        "messages": [AIMessage(content=response.answer)],
        "revision_count": 0,
        "reflection": response.reflection,
        "search_queries": response.search_queries,
    }


def research(state: ReflexionState):
    print("--- RESEARCHING ---")

    search_results = []

    for query in state["search_queries"]:
        result = tavily_search.invoke({"query": query})

        search_results.append(
            HumanMessage(content=f"Search query: {query}\nSearch results: {result}")
        )

    return {"messages": search_results}


def revisor(state: ReflexionState):
    print("--- REVISING ANSWER ---")

    messages = state["messages"] + [
        HumanMessage(content=f"Previous reflection:\n{state['reflection']}")
    ]

    response: ReviseAnswer = revisor_chain.invoke({"messages": messages})

    return {
        "messages": [AIMessage(content=response.answer)],
        "reflection": response.reflection,
        "revision_count": state["revision_count"] + 1,
    }


def should_continue(state: ReflexionState):
    if state["revision_count"] >= MAX_REVISION:
        print("--- MAX REVISION COUNT IS REACHED ---")
        return END
    print("--- CONITNUE TO REASEARCH ---")
    return "research"


builder = StateGraph(ReflexionState)

builder.add_node("draft", draft)
builder.add_node("research", research)
builder.add_node("revisor", revisor)

builder.add_edge(START, "draft")
builder.add_edge("draft", "research")
builder.add_edge("research", "revisor")

builder.add_conditional_edges(
    "revisor", should_continue, {"research": "research", END: END}
)

app = builder.compile()


if __name__ == "__main__":
    result = app.invoke(
        {
            "messages": [
                HumanMessage(content="What are the main benefits of using LangGraph?")
            ],
            "reflection": "",
            "search_queries": [],
            "revision_count": 0,
        }
    )

    # print("\n--- FINAL ANSWER ---")
    # print(result["messages"][-1].content)

    print("\n--- GRAPH STRUCTURE ---")
    print(app.get_graph().draw_mermaid())
