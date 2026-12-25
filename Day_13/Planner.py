from openai import OpenAI
from dotenv import load_dotenv
import json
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
def ai_planner(state,tools):
    tool_description=build_tool_description(tools)


    #* create the prompt that combine th e tool name, descsipiton and the clear command what i have do 

    prompt=f"""
You are an AI Planner.

Your job is to decide ONLY the
next action.

User Request:

{state["user_request"]}

Completed Actions:

{state["actions"]}

Previous Observations:

{state["observation"]}

Available Tools:

{tool_description}

Rules:

1. Choose only ONE next action.

2. Never repeat an action that has
   already been completed.

3. Use the observations to decide
   what is still required.

4. If the user's request has been
   completely satisfied, return FINISH.

5. Return ONLY valid JSON.

6. Do not explain your answer.

Use exactly this format:

{{
    "tool": "tool_name",
    "arguments": {{
        "argument_name": "argument_value"
    }}
}}

For FINISH, return:

{{
    "tool": "FINISH",
    "arguments": {{}}
}}

Next Action:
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


    result= response.choices[0].message.content.strip()
    return json.loads(result)


    



