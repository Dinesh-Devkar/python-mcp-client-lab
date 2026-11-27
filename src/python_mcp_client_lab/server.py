# from fastmcp import FastMCP
# mcp=FastMCP(name='Math-Server')

from mcp.server.mcpserver import MCPServer

mcp=MCPServer('Math-Server')

@mcp.tool('add')
def add(first_number:int,second_number:int)->int:
    '''add two numbers and return their sum'''
    return first_number+second_number

@mcp.tool('sub')
def sub(first_number:int,second_number:int)->int:
    '''take two numbers and return substraction'''
    return first_number-second_number

@mcp.tool('mul')
def mul(first_number:int,second_number:int)->int:
    '''multiply two numbers and return their value'''
    return first_number*second_number

@mcp.tool('div')
def div(first_number:int,second_number:int)->int:
    '''return the division of two numbers'''
    return first_number/second_number


if __name__ == '__main__':
    mcp.run(transport="stdio")


# import logging
# import sys

# # Force logging to stderr
# logging.basicConfig(
#     level=logging.INFO,
#     format="%(asctime)s - %(levelname)s - %(message)s",
#     stream=sys.stderr,
#     force=True
# )

# logger = logging.getLogger("my-mcp-server")

# logger.info("Loading MCP server...")

# from mcp.server.fastmcp import FastMCP

# mcp = FastMCP("My MCP Server")


# @mcp.tool()
# def add(a: int, b: int) -> int:
#     """Add two numbers."""
#     logger.info("Executing add tool")
#     return a + b


# logger.info("MCP server initialized")