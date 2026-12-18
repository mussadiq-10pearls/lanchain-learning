from graph.state import GraphState
from graph.chains.generations import generation_chain


def generate(state: GraphState):
    print("---GENERATING ANSWER---")

    question = state["question"]
    documents = state["documents"]

    context = "\n\n".join(document.page_content for document in documents)

    generation = generation_chain.invoke(
        {
            "question": question,
            "context": context,
        }
    )

    return {"generation": generation}
