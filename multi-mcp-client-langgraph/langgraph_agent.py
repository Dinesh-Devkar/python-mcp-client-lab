
import asyncio
import os

from dotenv import load_dotenv

from langgraph.checkpoint.memory import InMemorySaver

from langchain_openai import ChatOpenAI
from langchain.mcp import MCPAdapter

from langchain_core.messages import (
    HumanMessage,
    SystemMessage
)

from langgraph.graph import (
    StateGraph,
    MessagesState,
    START,
    END
)

from langgraph.prebuilt import (
    ToolNode,
    tools_condition
)

from config import SERVERS


load_dotenv()

SYSTEM_PROMPT = """
You are a sales intelligence assistant.

Use the available MCP tools to retrieve account
information and perform mathematical calculations.

Never invent account scores.
Explain recommendations using verified tool results.
"""


async def build_graph(llm,tools,checkpointer=None):

    # 1 Bind tools

    llm_with_tools= llm.bind_tools(tools)

    # 2. Define the LLM node

    async def llm_node(state:MessagesState):

        messages= [
            SystemMessage(content=SYSTEM_PROMPT),
            *state['messages']
        ]

        response= await llm_with_tools.ainvoke(messages)

        return {
            "messages": [response]
        }


     # 3. Create the graph
    workflow= StateGraph(MessagesState)

      # 4. Register nodes
    workflow.add_node('llm',llm_node)
    workflow.add_node('tools',ToolNode(tools))

       # 5. Define graph edges
    workflow.add_edge(START,'llm')
    workflow.add_conditional_edges('llm',tools_condition,{'tools':'tools',END:END})
    workflow.add_edge('tools','llm')

        # 6. Compile the graph and return
    return workflow.compile(checkpointer=checkpointer)


async def main():

    llm= ChatOpenAI(model=os.environ['OPENAI_MODEL'])
    checkpointer=InMemorySaver()

    async with MCPAdapter(SERVERS) as adapter:

        print("Its done bro")

        tools = await adapter.list_tools()

        print("Available MCP Tools:")

        for tool in tools:
            print("-", tool.name)


        agent= await build_graph(llm=llm,tools=tools,checkpointer=checkpointer)
        config = {"configurable": {
            "thread_id": "sales-chat-001"
            },
            "recursion_limit": 25
            }
        result1= await agent.ainvoke(input= {
        "messages": [
            HumanMessage(
                content=(
                    "Retrieve the score and "
                    "profile of ACME123."
                )
            )
        ]
    },config=config)

        print(result1["messages"][-1].content)

        print("\n ============================== \n")

        result2= await agent.ainvoke({
        "messages": [
            HumanMessage(
                content=(
                    "What was the score of "
                    "the account we discussed?"
                )
            )
        ]
    },
    config=config)

        print(result2["messages"][-1].content)


        print("\n ================================ \n")

        print("STATE")

        print(list(agent.get_state_history(config=config)))


        
        # 9. Invoke the graph
        # result = await agent.ainvoke(
        #     {
        #         "messages": [
        #             HumanMessage(
        #                 content=(
        #                     "Retrieve the scores of "
        #                     "ACME123 and TECH456. "
        #                     "Calculate the difference "
        #                     "using the calculator and "
        #                     "recommend which account "
        #                     "should be prioritized."
        #                 )
        #             )
        #         ]
        #     },
        #     config={"recursion_limit": 25}
        # )

        # # 10. Display final answer
        # print("\nFinal Answer:")
        # print(result["messages"][-1].content)

if __name__ == "__main__":
    asyncio.run(main=main())

