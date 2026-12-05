
import asyncio
import os

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain.mcp import MCPAdapter
from langchain.agents import create_agent

from config import SERVERS


load_dotenv()


async def main():

    # 1. Initialize LLM
    llm = ChatOpenAI(
        model=os.environ["OPENAI_MODEL"]
    )

    # 2. Connect to MCP servers
    async with MCPAdapter(SERVERS) as adapter:

        # 3. Discover MCP tools
        tools = await adapter.list_tools()

        # 4. Create LangChain agent
        agent = create_agent(
            model=llm,
            tools=tools,
            system_prompt=(
                "You are a sales intelligence assistant. "
                "Use available MCP tools to retrieve "
                "account information and perform arithmetic. "
                "Never invent account scores."
            )
        )

        # 5. Invoke agent
        response = await agent.ainvoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": (
                            "Retrieve the sales propensity "
                            "scores of ACME123 and TECH456. "
                            "Calculate the difference using "
                            "the calculator and recommend "
                            "which account to prioritize."
                        )
                    }
                ]
            },
            config={"recursion_limit": 25}
        )

        # 6. Display final response
        print("\nFinal Answer:")
        print(response["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
