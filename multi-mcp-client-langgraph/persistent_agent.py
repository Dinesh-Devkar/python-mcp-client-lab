
import asyncio
import os

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain.mcp import MCPAdapter
from langchain_core.messages import HumanMessage

from langgraph.checkpoint.sqlite.aio import (
    AsyncSqliteSaver
)

from langgraph_agent import build_graph
from config import SERVERS


load_dotenv()


async def main():

    llm = ChatOpenAI(
        model=os.environ["OPENAI_MODEL"]
    )

    thread_id = input("Enter conversation ID: ").strip()

    if not thread_id:
        thread_id = "default-chat"

    config = {
        "configurable": {
            "thread_id": thread_id
        },
        "recursion_limit": 25
    }

    # Manage database connection lifecycle
    async with AsyncSqliteSaver.from_conn_string(
        "chatbot.db"
    ) as checkpointer:

        # Manage MCP connection lifecycle
        async with MCPAdapter(SERVERS) as adapter:

            tools = await adapter.list_tools()

            chatbot = await build_graph(
                llm=llm,
                tools=tools,
                checkpointer=checkpointer
            )

            print("\nMCP Chatbot is ready.")
            print("Enter 'exit' to stop.")

            while True:

                query = await asyncio.to_thread(
                    input,
                    "\nYou: "
                )

                if query.lower().strip() == "exit":
                    break

                if not query.strip():
                    continue

                result = await chatbot.ainvoke(
                    {
                        "messages": [
                            HumanMessage(content=query)
                        ]
                    },
                    config=config
                )

                print(
                    "\nAssistant:",
                    result["messages"][-1].content
                )


if __name__ == "__main__":
    asyncio.run(main())
