
import asyncio
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters


BASE_DIR = Path(__file__).resolve().parent


async def main():

    # Local Calculator MCP Server
    calculator_server = StdioServerParameters(
        command=sys.executable,
        args=[
            str(
                BASE_DIR
                / "servers"
                / "calculator_server.py"
            )
        ]
    )

    # HTTP Sales MCP Server
    sales_server = "http://127.0.0.1:8000/mcp"

    # Create independent clients
    calculator_client = Client(calculator_server)
    sales_client = Client(sales_server)

    # Connect both clients
    async with calculator_client, sales_client:

        # Discover Calculator tools
        calculator_tools = await calculator_client.list_tools()

        print("\nCalculator Tools:")

        for tool in calculator_tools.tools:
            print(tool.name)

        # Discover Sales tools
        sales_tools = await sales_client.list_tools()

        print("\nSales Tools:")

        for tool in sales_tools.tools:
            print(tool.name)

        # Call Calculator server
        calculation = await calculator_client.call_tool(
            "addition",
            {
                "first_number": 100,
                "second_number": 50
            }
        )

        print("\nCalculation:")
        print(calculation.structured_content)

        # Call Sales server
        score = await sales_client.call_tool(
            "get_account_score",
            {"account_id": "ACME123"}
        )

        print("\nAccount Score:")
        print(score.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
