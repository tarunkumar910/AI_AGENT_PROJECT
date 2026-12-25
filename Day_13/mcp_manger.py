from mcp_client import(connect,disconnect,discover_tools,execute_tool)


async def create_tool_registry(servers):

    
    clients=[] #! as it have multiple mcp client this will keep list off all servers clinet
    tool_registry={} #* store all the info related tool 



    #! iterate through one by one server and collect all the tools data
    for server in servers:
        client=await connect(server)
        clients.append(client)

        tools=await discover_tools(client)
       

        for tool in tools:
            tool_registry[tool.name]={"client":client,
                                      "tool":tool}
            
            


    return clients,tool_registry


async def close_servers(clients):
    for client in clients:
        print(client)
        await disconnect(client)


async def run_tool(
    tool_registry,
    tool_name,
    arguments
):

    entry = tool_registry.get(
        tool_name
    )

    if entry is None:

        raise ValueError(
            f"Unknown tool: {tool_name}"
        )

    return await execute_tool(
        entry["client"],
        tool_name,
        arguments
    )