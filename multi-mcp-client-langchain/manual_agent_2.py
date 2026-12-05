
import asyncio
import os

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain.mcp import MCPAdapter

from langchain_core.messages import (
    HumanMessage,
    SystemMessage,
    ToolMessage
)

from config import SERVERS


load_dotenv()


async def main():

    llm = ChatOpenAI(
        model=os.environ["OPENAI_MODEL"]
    )

    async with MCPAdapter(SERVERS) as adapter:

        # 1. Discover MCP tools
        tools = await adapter.list_tools()

        # 2. Create tool routing dictionary
        tools_by_name = {
            tool.name: tool
            for tool in tools
        }

        # 3. Bind tools to the model
        llm_with_tools = llm.bind_tools(tools)

        # 4. Initialize conversation
        messages = [

            SystemMessage(
                content=(
                    "You are a sales intelligence assistant. "
                    "Use available tools to retrieve account "
                    "information. Use calculator tools for "
                    "arithmetic. Never invent account scores."
                )
            ),

            HumanMessage(
                content=(
                    "Retrieve the scores of accounts "
                    "ACME123 and TECH456. "
                    "Calculate the difference between "
                    "their scores using the calculator, "
                    "and tell me which should be prioritized "
                    "based on the score."
                )
            )

        ]

        # 5. Agent execution loop
        MAX_ITERATIONS = 10

        for iteration in range(MAX_ITERATIONS):

            print(f"\nIteration: {iteration + 1}")

            # Invoke LLM
            ai_message = await llm_with_tools.ainvoke(
                messages
            )

            messages.append(ai_message)

            # If no more tool calls, finish
            if not ai_message.tool_calls:

                print("\nFinal Answer:")
                print(ai_message.content)

                break

            # Otherwise execute requested tools
            for tool_call in ai_message.tool_calls:

                tool_name = tool_call["name"]

                print("\nSelected Tool:", tool_name)
                print("Arguments:", tool_call["args"])

                tool = tools_by_name.get(tool_name)

                if tool is None:

                    tool_message = ToolMessage(
                        content="Requested tool is unavailable.",
                        tool_call_id=tool_call["id"],
                        status="error"
                    )

                else:

                    # Pass the complete tool-call object
                    tool_message = await tool.ainvoke(
                        tool_call
                    )

                print("Tool Result:", tool_message.content)

                # Return tool result to conversation
                messages.append(tool_message)

        else:
            print("Maximum agent iterations reached.")


if __name__ == "__main__":
    asyncio.run(main())
