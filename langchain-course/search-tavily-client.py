from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from tavily import TavilyClient

load_dotenv()
import truststore

truststore.inject_into_ssl()
tavilyClient = TavilyClient()


@tool
def search(query: str) -> str:
    """
    This is a tool to search the internet
    Args:
        query: the query to search for
    returns:
        The search result

    """
    print(f"Searching for {query}")
    response = tavilyClient.search(
        query=query,
        search_depth="basic",
        max_results=1,
        include_raw_content=False,
        include_images=False,
    )
    return str(response)


llm = ChatOllama(temperature=0, model="qwen2.5:7b")
tools = [search]
agent = create_agent(model=llm, tools=tools)


def main():
    print("Hello from langchain-course!")
    response = agent.invoke(
        {
            "messages": HumanMessage(
                content="Search for AI engineer jobs on linkedin open for Karachi city, list them down"
            )
        }
    )
    print(response)


if __name__ == "__main__":
    main()
