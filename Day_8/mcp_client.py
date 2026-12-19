from fastmcp import Client
from pathlib import Path




#! This is will connect to the mcp server and get the tool
async def connect():
    """Connect to the MCP Server."""

    client = Client(Path("server.py"))

    await client.__aenter__()
    print("Connected to MCP Server.")
    return client




#* this will disconnect to the server 
async def disconnect(client):
    """Close the MCP Connection."""

    await client.__aexit__(
        None,None,None
    )





#! this will connect and get the tool which is required to get the details
async def discover_tools(client):
    """Retrieve all tools from the server."""

    tools=await client.list_tools()

    return tools




#* this will excute the tool that will get form the MCP server 
async def execute_tool(client,tool_name,arguments=None):
    """Execute a tool."""

    if arguments is None:
        arguments={}
        result=await client.call_tool(
            tool_name,arguments
        )

        return result

