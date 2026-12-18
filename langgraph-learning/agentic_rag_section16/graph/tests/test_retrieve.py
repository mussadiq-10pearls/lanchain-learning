from dotenv import load_dotenv

load_dotenv()
from graph.nodes.retrieve import retrieve

results = retrieve(
    {"question": "What are the responsibilties of software prohject manager?"}
)

documents = results["documents"]

for index, result in enumerate(documents, start=1):
    print(f"--- RESULT {index} ----")
    print(result.page_content[:500])
    print("metadata:", result.metadata)
