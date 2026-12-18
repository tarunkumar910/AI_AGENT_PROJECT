# adding the tools that help for more accurate and specific response from the ai model


from openai import OpenAI  # basicaly use for the communication with ai models
from dotenv import load_dotenv  # use to get data store in .env file
from tool_manager import execute_tool  # importing the tool manager to use the tools
import os

# Rich library imports
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.markdown import Markdown
from rich.theme import Theme
from rich import box


# Create a beautiful terminal console
custom_theme = Theme({
    "info": "bold cyan",
    "success": "bold green",
    "question": "bold yellow",
    "error": "bold red"
})

console = Console(theme=custom_theme)


load_dotenv()  # load the data from .env file


# the process of communicaation with ai model(ollama)
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)
 

# Welcome screen
console.print(
    Panel(
        "[bold cyan]AI ASSISTANT[/bold cyan]\n"
        "[dim]Powered by Python + Ollama[/dim]",
        border_style="cyan",
        box=box.DOUBLE,
        padding=(1, 4)
    )
)

msg=[
    {
        "role":"system",
        "content":"You are a helpful assistant. Explain every concept and also use the examples"
    }
] # this is use to give memory to the ai model

console.print("\n[info]What is your question?[/info]")

question = Prompt.ask("[question]You[/question]", default="exit")


# this will help to ask multpile questions to the ai model until the user type exit

while question.lower()!= "exit":
    

    # send the qeustion to the ai model and get the response
    with console.status("[bold cyan]AI is thinking...[/bold cyan]", spinner="dots"):

        answer=execute_tool(question)  # Execute the tool based on the question

        if answer is None:  # If no tool matches the question, send it to the AI model
            msg.append(
                        {
                            "role":"User",
                            "content":question
                        }
                    )
        
            response = client.chat.completions.create(
                model=os.getenv("Model"),

                messages=msg
                

            )
            # display the response from the ai model 
            answer = response.choices[0].message.content
            msg.append(
                    {
                        "role":"AI",
                        "content":answer
                    }
                )


    

    console.print(
        Panel(
            Markdown(answer or "No response received."),
            title="[bold green]AI Response[/bold green]",
            border_style="green",
            box=box.ROUNDED,
            padding=(1, 2)
        )
    )


   

    console.print("\n[info]What is your question?[/info]")

    question = Prompt.ask("[question]You[/question]", default="exit")


 


