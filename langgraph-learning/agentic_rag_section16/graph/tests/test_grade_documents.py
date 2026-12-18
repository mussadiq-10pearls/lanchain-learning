from dotenv import load_dotenv

load_dotenv()

from graph.nodes.retrieve import retrieve
from graph.nodes.grade_documents import grade_documents

question = "What are the responsibilities of a software project manager?"

retrieval_result = retrieve({"question": question})

state = {
    "question": question,
    "documents": retrieval_result["documents"],
}

result = grade_documents(state)

print("\n--- GRADING RESULT ---")
print("Relevant documents:", len(result["documents"]))
print("Web search required:", result["web_search"])
