from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

# the process of communicaation with ai model(ollama)
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

def choose_tool(user_request):
    planner_prompt=f"""
You are AI planner.

Availabe tools:

1. get_current_time
   Use when the user ask for the current date or time

2. roll_dice
   Use when the user ask to roll a dice.

3. generate_password
   Use when the user want a password

If no tools is reqired, return only:

none

Return the tool name only name.

User Request: {user_request}
"""


    response=client.chat.completions.create (
        model=os.getenv("Model"),
        messages=[{
            "role":"system",
            "content":"You are an AI planner."
        },
        {
            "role":"user",
            "content":planner_prompt
        }
        ]
    )


    return response.choices[0].message.content.strip()


