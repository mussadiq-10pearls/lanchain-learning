from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_tavily import TavilySearch
import truststore

truststore.inject_into_ssl()

load_dotenv()


llm = ChatOllama(temperature=0, model="qwen2.5:7b")
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)


def main():
    print("Hello from langchain-course!")
    response = agent.invoke(
        {"messages": HumanMessage(content="Get the top trending news")}
    )
    print(response)


if __name__ == "__main__":
    main()
