from dotenv import load_dotenv

load_dotenv()

from graph.nodes.web_search import web_search

result = web_search({"question": "What are the latest developments in LangGraph?"})

print("\n--- WEB SEARCH RESULT ---")
print(result)

print("\n--- RESULT TYPE ---")
print(type(result["documents"]))
