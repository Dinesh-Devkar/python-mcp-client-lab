from pathlib import Path
from fastmcp import Client
import asyncio

async def main():
    server_path = Path(__file__).with_name('server.py').resolve()

    async with Client(server_path) as client:
        print("STDIO Client Connected")


        available_tools = await client.list_tools()
        
        for tool in available_tools:
            print(f"Tool_Name : {tool.name}")
            print(f"Tool_Descripton : {tool.description}")
            print("\n ===================================== \n")
        
        
        available_prompts = await client.list_prompts()
        
        for prompt in available_prompts:
            print(f"Prompt_Description : {prompt.description}")



if __name__ == '__main__':
    asyncio.run(main=main())