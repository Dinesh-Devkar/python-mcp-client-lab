# import asyncio
# import os
# import sys
# from pathlib import Path
# from mcp import Client,StdioServerParameters

# async def main():
#     server_path = (Path(__file__).with_name('server.py').resolve())

#     # 1. Configure local stdio transport
#     server = StdioServerParameters(
#         command=sys.executable,
#         args=[str(server_path)]
#     )

#     # 2. Connect to the client
#     async with Client(server=server) as client:
#         print("Connected successfully!")
#         print("Protocol:", client.protocol_version)


#         tools= await client.list_tools()

#         for tool in tools.tools:
#             print(tool.name)
#             print(tool.input_schema)
#             print('------------')

#         # print(tools)

#         result= await client.call_tool('add',{'first_number':10,'second_number':40})
#         # 5. Process response
#         if result.is_error:
#             print("Tool failed:", result.content)
#         else:
#             print(
#                 "Result:",
#                 result.structured_content
#             )

# if __name__ == '__main__':
#     asyncio.run(main())