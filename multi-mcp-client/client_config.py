from pathlib import Path
from fastmcp import Client
import asyncio
import sys

BASE_DIR = Path(__file__).resolve().parent
async def main():

    SERVERS={
        "mcpServers":{
            "calculator-server":{
                "command":sys.executable,
                "args":[
                    str(
                    BASE_DIR
                    / "servers"
                    / "calculator_server.py"
                )
                ]
            },
            'sales-server':{
                'url':"http://127.0.0.1:8000/mcp"
            }
        }
    }

    async with Client(SERVERS) as client:
        print("Multiple Servers Connected")

        available_tools = await client.list_tools()

        print("Available Tools : ")

        for tool in available_tools:
            print(f"Tool Name : {tool.name}")
            print(f"Tool Description : {tool.description}")

            print("\n =============================== \n ")


        # Execute Calculator tool
        calculation = await client.call_tool(
            "calculator-server_addition",
            {
                "first_number": 100,
                "second_number": 50
            }
        )

        print("\nCalculation:", calculation.data)


if __name__ == "__main__":
    asyncio.run(main=main())