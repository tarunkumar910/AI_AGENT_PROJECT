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
def ai_planner(state,tools):
    tool_description=build_tool_description(tools)


    #* create the prompt that combine th e tool name, descsipiton and the clear command what i have do 

    prompt=f"""
You are an AI planner.

Your job is to select the next unfinished task
and the best tool to complete it.

User Request:

{state["user_request"]}

Relevant Previous Memories:
{state["memories"]}

Tasks:

{state["tasks"]}

Pending Tasks:

{[
    item["task"]
    for item in state["tasks"]
    if item["status"] == "pending"
]}

Completed Actions:

{state["actions"]}

Observations:

{state["observation"]}

Intermediate Results:

{state["results"]}

Available Tools:

{tool_description}

Rules:

1. Select only ONE pending task.

2. The TASK must be copied EXACTLY from the
   pending task list.

3. Do not change the task wording.

4. Do not select a completed task.

5. Select the best available tool for that task.

6. Use previous observations and results.

7. If an action failed, reconsider the task.

8. If there are no pending tasks,
   return ONLY the word:

FINISH

9. If tasks are still pending, return exactly
   two lines in this format:

TASK: <exact pending task>
TOOL: <tool_name>

10. Do not explain anything.
11. IF the request can be answered directly using conversational memory, standard knowledge, or if tasks list is empty/NONE, respond ONLY with: FINISH

Next Decision:
"""

    response=client.chat.completions.create (
        model=os.getenv("Model"),
        messages=[
        {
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


    



