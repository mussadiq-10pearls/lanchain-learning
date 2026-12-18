from graph.chains.retrieval_grader import retrieval_grader
from graph.state import GraphState


def grade_documents(state: GraphState):
    print("--- GRADING DOCS ---")

    question = state["question"]
    documents = state["documents"]

    relevant_documents = []

    for document in documents:
        result = retrieval_grader.invoke(
            {"question": question, "document": document.page_content}
        )

        if result.binary_score == "yes":
            relevant_documents.append(document)

    web_search = len(relevant_documents) == 0

    print(f"Relevant documents: {len(relevant_documents)}")
    print(f"Web search required: {web_search}")

    return {
        "documents": relevant_documents,
        "web_search": web_search,
    }
