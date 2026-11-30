from pathlib import Path
from fastmcp import Client
import asyncio

async def main():
    server_path = Path(__file__).with_name('server.py').resolve()

    async with Client(server_path) as client:
        print("STDIO Client Connected")



if __name__ == '__main__':
    asyncio.run(main=main())