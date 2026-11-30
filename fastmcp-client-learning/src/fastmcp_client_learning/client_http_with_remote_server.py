from fastmcp import Client
import asyncio 


async def main():
    server_path= 'https://student-manager-mcp-server.fastmcp.app/mcp'

    async with Client(server_path,auth="oauth") as client:
        print("Remote Server Connected Successfully")

        available_tools= await client.list_tools()

        for tool in available_tools:
            print(f"Tool_Name : {tool.name}")
            print(f"Tool_Descripton : {tool.description}")
            print("\n ===================================== \n")


if __name__ == '__main__':
    asyncio.run(main=main())
