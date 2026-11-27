from fastmcp import Client
import asyncio

async def main():
    async with Client(
        "http://127.0.0.1:8000/mcp"
    ) as client:
        print('successfull connection')

        available_tools = await client.list_tools()

        for tool in available_tools:
            print(tool.name)
            print(tool.description)
            print("--------------------------")

            result = await client.call_tool('mul',{'first_number':200,'second_number':20})
            print(result.structured_content)

if __name__ == '__main__':
    asyncio.run(main())