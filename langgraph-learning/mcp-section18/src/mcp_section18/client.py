from dotenv import load_dotenv

load_dotenv()

import asyncio
from pathlib import Path

from langchain.mcp import MCPAdapter
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI


async def main():
    server_path = Path(__file__).parent / "main.py"

    async with MCPAdapter(server_path) as adapter:
        tools = await adapter.list_tools()

        model = ChatOpenAI(model="gpt-4.1-mini", temperature=0)

        agent = create_agent(
            model=model,
            tools=tools,
            system_prompt="You are an employee directory assistant. Use the available tools to answer employee questions.",
        )

        result = await agent.ainvoke(
            {"messages": [{"role": "user", "content": "Who works in IT?"}]}
        )

        print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
