from dotenv import load_dotenv

load_dotenv()

from graph.nodes.retrieve import retrieve
from graph.nodes.grade_documents import grade_documents
from graph.nodes.generate import generate

question = "What are the responsibilities of a software project manager?"

retrieval_result = retrieve({"question": question})

state = {
    "question": question,
    "documents": retrieval_result["documents"],
}

grading_result = grade_documents(state)

state.update(grading_result)

generation_result = generate(state)

print("\n--- FINAL ANSWER ---")
print(generation_result["generation"])
