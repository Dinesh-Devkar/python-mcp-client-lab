from contextlib import AsyncExitStack
from mcp import Client,StdioServerParameters
import sys
from pathlib import Path

import asyncio

BASE_DIR = Path(__file__).resolve().parent


async def main():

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

    servers = {
        "calculator": calculator_server,
        "sales": "http://127.0.0.1:8000/mcp"
    }

    clients = {}

    async with AsyncExitStack() as stack:

        for server_name, connection in servers.items():

            client = await stack.enter_async_context(
                Client(connection)
            )

            clients[server_name] = client

        # All clients are connected here

        result = await clients["calculator"].call_tool(
            "get_account_score",
            {"account_id": "ACME123"}
        )

        print(result.structured_content)

    # All entered client contexts are cleaned up here



if __name__ == "__main__":
    asyncio.run(main=main())