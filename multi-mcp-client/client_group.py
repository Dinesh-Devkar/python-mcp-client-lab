from pathlib import Path
from fastmcp import Client,ClientGroup
import asyncio

async def main():
    BASE_DIR=Path(__file__).resolve().parent
    calculator_client= Client(BASE_DIR / "servers" / "calculator_server.py")

    sales_client= Client("http://127.0.0.1:8000/mcp")

    group=ClientGroup({
        "calculator": calculator_client,
        "sales": sales_client
    })

    async with group:
        print("All Servers Connected")

        available_tools = await group.list_tools()

        print("Available Tools : ")
    
        for tool in available_tools:
            print(f"Tool Name : {tool.name}")
            print(f"Tool Description : {tool.description}")
    
            print("\n =============================== \n ")   

        status_1 = await group.call_tool(name='sales_get_status',arguments={}) 

        print(status_1)

        route = await group.resolve_tool(
        "sales_get_account_score" )

        print(route.upstream_name)
        print(route.client)

        print(F"BASE_DIR : {BASE_DIR}")


if __name__ == "__main__":
    asyncio.run(main=main())