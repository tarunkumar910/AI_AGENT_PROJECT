from mcp_manger import run_tool


async def execute_action(action,state, tool_registory):

    tool_name=action["tool"]
    arguments=action.get("arguments",{})

    result=await run_tool(tool_registory,tool_name,arguments)

    if hasattr (result,"content"): #! check whether any content is their or not

        if result.content:
            print(result.content[0].text)
            return result.content[0].text

        

    print(str(result))
    return str(result)
        