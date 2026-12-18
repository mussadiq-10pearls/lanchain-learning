from langgraph.graph import StateGraph, START, END

from graph.state import GraphState
from graph.nodes.retrieve import retrieve
from graph.nodes.grade_documents import grade_documents
from graph.nodes.web_search import web_search
from graph.nodes.generate import generate


def decide_to_generate(state: GraphState):
    print("---DECIDING NEXT STEP---")

    if state["web_search"]:
        print("---ROUTING TO WEB SEARCH---")
        return "web_search"

    print("---ROUTING TO GENERATE---")
    return "generate"


workflow = StateGraph(GraphState)

# Register nodes
workflow.add_node("retrieve", retrieve)
workflow.add_node("grade_documents", grade_documents)
workflow.add_node("web_search", web_search)
workflow.add_node("generate", generate)

# Define edges
workflow.add_edge(START, "retrieve")
workflow.add_edge("retrieve", "grade_documents")

# Conditional routing after grading
workflow.add_conditional_edges(
    "grade_documents",
    decide_to_generate,
    {
        "web_search": "web_search",
        "generate": "generate",
    },
)

workflow.add_edge("web_search", "generate")
workflow.add_edge("generate", END)

graph = workflow.compile()
