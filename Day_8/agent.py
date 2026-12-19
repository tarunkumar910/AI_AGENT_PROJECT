from openai import OpenAI
from dotenv import load_dotenv
import asyncio
from Planner import ai_planner #! this will help to find the which tool is the best for the user request
import os

# Load configuration
load_dotenv()

# Create AI client
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)


#! import all the function form mcp client
from mcp_client import (
    connect,
    disconnect,
    discover_tools,
    execute_tool
)




def generate_response(user_request,tool_result):
    prompt=f"""
The user asked:
{user_request}
The tool returend:
{tool_result}

Respond directly to the user in a natural, conversational way.

Use the tool result as the factual source.
Transform raw tool output into a human-friendly answer.
Do not simply copy raw values when a natural sentence would be better.
Do not add information that is not needed to answer the request.
Do not mention tools, internal processing, planning, or reasoning.
Keep the response concise.

"""
    response = client.chat.completions.create (

        model=os.getenv("Model"),

        messages=[

            {
                "role": "user",
                "content": prompt
            }

        ]

    )

    return response.choices[0].message.content









#! all import connection from mcp server and run the import part of agent
async def main():



#! step 1: Connect to the MCP server
    client= await connect()





#* step 2: Discover all availabe toll
    tools= await discover_tools(client)

    print()
    print("Availabe Tools")
    print("---------")


    for tool in tools:
        print(tool.name)
        print() 

#! step 3: Planner take the user input(question). create tool descritpion and find the best tool 

#! take user question
    user_request = input("User: ")



#! fin which tool is best suited 
    tool_name=ai_planner(user_request,tools)



    print()
    print("Planner selected", tool_name)





#* Step 5: Execute the selected tool.
    tool_result = await execute_tool(client, tool_name)






#! step 6: Genrate a natural language response. 
    final_response=generate_response(user_request,tool_result)


    print(final_response)




     #! disconnet the mcp client   
    await disconnect(
        client
    )


#! this will run the main function of the program 
if __name__ == "__main__":

    asyncio.run(main())
