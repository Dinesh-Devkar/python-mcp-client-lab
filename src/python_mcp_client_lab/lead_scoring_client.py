
import asyncio
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters
from mcp.types import TextContent


async def main():

    # 1. Find our server script
    server_path = (
        Path(__file__)
        .with_name("lead_scoring_server.py")
        .resolve()
    )

    # 2. Configure stdio connection
    server = StdioServerParameters(
        command=sys.executable,
        args=[str(server_path)]
    )

    # 3. Connect to MCP server
    async with Client(server) as client:

        print("Connected!")

        # Inspect server metadata
        print("Protocol:", client.protocol_version)
        print("Server:", client.server_info)
        print("Capabilities:", client.server_capabilities)

        # 4. Discover tools
        response = await client.list_tools()

        for tool in response.tools:
            print("\nTool:", tool.name)
            print("Description:", tool.description)
            print("Input Schema:", tool.input_schema)

        # 5. Execute tool
        result = await client.call_tool(
            "get_account_score",
            {"account_id": "ACME123"}
        )

        # 6. Process result
        if result.is_error:
            for block in result.content:
                if isinstance(block, TextContent):
                    print("Tool error:", block.text)
        else:
            print(
                "Structured Result:",
                result.structured_content
            )

        response = await inspect_context(client=client)

        print("\n ================================== \n")

        print(response)


async def inspect_context(client: Client):

    # 1. Discover resource templates
    templates = await client.list_resource_templates()

    print("\nAvailable Resource Templates:")
    for template in templates.resource_templates:
        print(template.uri_template)

    # 2. Read account profile
    resource = await client.read_resource(
        "crm://accounts/ACME123"
    )

    print("\nAccount Profile:")
    for item in resource.contents:
        if hasattr(item, "text"):
            print(item.text)

    # 3. Discover prompts
    prompts = await client.list_prompts()

    print("\nAvailable Prompts:")
    for prompt in prompts.prompts:
        print(prompt.name)

    # 4. Retrieve rendered prompt
    result = await client.get_prompt(
        "prepare_account_briefing",
        {"account_id": "ACME123"}
    )

    print("\nRendered Prompt:")
    for message in result.messages:
        print(message.role, message.content)



if __name__ == "__main__":
    asyncio.run(main())
