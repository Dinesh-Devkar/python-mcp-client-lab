from mcp.server import MCPServer
import asyncio


mcp=MCPServer('calculator_server')

@mcp.tool(name='addition')
def addition(first_number:float,second_number:float)->float:
    '''Add two numbers and return their sum.'''
    return first_number+second_number


@mcp.tool(name='substraction')
def substraction(first_number:float,second_number:float)->float:
    '''take two numbers and return their substraction.'''
    return first_number-second_number


if __name__ == "__main__":
    mcp.run(transport='stdio')

