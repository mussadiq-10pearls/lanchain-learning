from langchain_tavily import TavilySearch
from graph.state import GraphState
from langchain_core.documents import Document

web_search_tool = TavilySearch(max_results=4)


def web_search(state: GraphState):
    print("--- WEB SEARCH ---")

    web_search_result = web_search_tool.invoke({"query": state["question"]})

    document = [
        Document(
            page_content=result["content"],
            metadata={
                "url": result["url"],
                "title": result["title"],
            },
        )
        for result in web_search_result["results"]
    ]

    return {"documents": document}
