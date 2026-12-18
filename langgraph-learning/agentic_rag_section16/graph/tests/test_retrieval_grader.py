from dotenv import load_dotenv

load_dotenv()
from graph.chains.retrieval_grader import retrieval_grader

question = "What are the responsibilities of a software project manager?"

document = """
The Eiffel Tower is located in Paris, France.
It was completed in 1889 and is one of the most
recognizable landmarks in the world.
"""

result = retrieval_grader.invoke(
    {
        "question": question,
        "document": document,
    }
)

print(result)
print("Score:", result.binary_score)
