#* Today i learn how to AI to get what tool to excute 



from openai import OpenAI  # basicaly use for the communication with ai models
from dotenv import load_dotenv  # use to get data store in .env file
from Planner import choose_tool #! this is planner ai that will help me to find the which ai tool have to be used at the point
from tool_manager import execute_tool #* this will excute the tool that is being find the ai planner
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


console.print("\n[info]What is your question?[/info]")

question = Prompt.ask("[question]You[/question]",default="exit")







while question.lower()!= "exit":

    # send the qeustion to the ai model and get the response
    with console.status("[bold cyan]AI is thinking...[/bold cyan]", spinner="dots"):

    

        tool = choose_tool(question)
    
        if tool != "none":
        
            question=execute_tool(tool)
        
            question=f"""This is the output form the tool {question}. Properly answer the question.
        Keep it short"""





    
        
        
        response = client.chat.completions.create(
            model=os.getenv("Model"),

            messages=[{
                            "role": "user",
                            "content": question
                        }
                        ]
            

        )


    # display the respose
    answer = response.choices[0].message.content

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
