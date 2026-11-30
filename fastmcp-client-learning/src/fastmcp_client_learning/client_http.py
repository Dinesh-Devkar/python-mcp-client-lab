from fastmcp import Client
import asyncio


async def main():
    server_path='http://127.0.0.1:8000/mcp'

    async with Client(server_path) as client:
        print("Server Client Connected Successfully")

        result= await client.call_tool('get_account_score',{'account_id':'TECH456'})

        print(result.structured_content)

if __name__ == '__main__':
    asyncio.run(main=main())