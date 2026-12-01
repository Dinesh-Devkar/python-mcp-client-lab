import asyncio
import json
from fastmcp import ClientGroup,Client

async def main():

    with open ("servers.json","r") as file:
        config = json.load(file)

    group= ClientGroup.from_config(config=config)

    async with group:
        print("Connection Successfull With separate servers configuration files")

        available_tools = await group.list_tools()

        print("Available Tools : ")
    
        for tool in available_tools:
            print(f"Tool Name : {tool.name}")
            print(f"Tool Description : {tool.description}")
    
            print("\n =============================== \n ") 

        calculation, profile = await  asyncio.gather(
            group.call_tool(name='calculator_addition',arguments={'first_number':200,'second_number':100}),
            group.call_tool(name='sales_get_account_profile',arguments={'account_id':"TECH456"}))

        print(f"Addtiton is : {calculation}")
        print(f"Account Profile is : {profile}")
  

if __name__ == "__main__":
    asyncio.run(main=main())