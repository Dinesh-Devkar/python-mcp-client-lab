from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
import asyncio
from langchain.mcp import MCPAdapter
from config import SERVERS

load_dotenv()
async def main():
    llm= ChatOpenAI(model='gpt-6.2-sol')

    async with MCPAdapter(SERVERS) as adapter:
        print("Successful Connection")

        tools= await adapter.list_tools()

        llm_with_tools= llm.bind_tools(tools=tools)

        print("Tool Bind Successfully \n\n")


        response = await llm_with_tools.ainvoke(input=[HumanMessage(content="What is the propensity score of an account TECH456")])

        print("\nAI Message:")
        print(response)

        print("\nTool Calls:")
        print(response.tool_calls)

        print("\nContent:")
        print(response.content)
        

if __name__ == "__main__":
    asyncio.run(main=main())