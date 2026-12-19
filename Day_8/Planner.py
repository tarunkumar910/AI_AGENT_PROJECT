from openai import OpenAI
from dotenv import load_dotenv
import os

# Load configuration
load_dotenv()

# Create AI client
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

#! build tool description
def build_tool_description(tools):
    description=""
    for tool in tools:
        description+=f"""
Tool:
{tool.name}
Description:
{tool.description}
--------------------------------------------
"""
        return description





#! create an AI Planner which will decide which tool has to selected 
def ai_planner(user_request,tools):
    tool_description=build_tool_description(tools)


    #* create the prompt that combine th e tool name, descsipiton and the clear command what i have do 

    prompt=f"""
You are an AI Planner

Available tools

{tool_description}


Instructions:
1. Select the best tool.
2. Reply only with the tool name.
3. Do not explain.

User Request:
{user_request}
"""

    response=client.chat.completions.create (
        model=os.getenv("Model"),
        messages=[{
            "role":"system",
            "content":"You are an AI planner."
        },
        {
            "role":"user",
            "content":prompt
        }
        ]
    )


    return response.choices[0].message.content.strip()


    



