import asyncio
from pprint import pprint
from langchain_core.tools import BaseTool
from langchain.mcp import MCPAdapter
from config import SERVERS


async def main():
    async with MCPAdapter(SERVERS) as adapter:
        print("MCPAdapter Connected")

        # tools= await adapter.list_tools()

        tools = await adapter.list_tools()

        # for tool in tools:

        #     print("\n" + "=" * 60)

        #     print("Name:", tool.name)

        #     print("Description:", tool.description)

        #     print("Python Type:", type(tool).__name__)

        #     print(
        #         "Is LangChain Tool:",
        #         isinstance(tool, BaseTool)
        #     )

        #     print("Input Schema:")
        #     pprint(tool.args_schema)

        tools_by_name = {tool.name:tool for tool in tools}

        # response= await tools[0].ainvoke({'first_number':20,'second_number':30})
        # print(response)

        response= await tools_by_name['sales_get_account_profile'].ainvoke({'account_id':'ACME123'})
        print(response)






if __name__ == "__main__":
    asyncio.run(main())
