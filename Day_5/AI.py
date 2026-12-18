#//* in This file i have added feature that will allow to read the file and answer the question accordingly



from typing import Any

from openai import OpenAI  #//* basicaly use for the communication with ai models
from dotenv import load_dotenv  #//* use to get data store in .env file
from tool_manager import execute_tool, read_file_content  #//* importing the tool manager to use the tools
import os




#//* Rich library imports
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.markdown import Markdown
from rich.theme import Theme
from rich import box


#//* write the main AI functionn over hear that can run or even any other file can import and use this function
def ai_model(question):
                msg.append({ "role":"User", "content":question } )
                
    #//* send the question to the AI model and get the response
                response = client.chat.completions.create(
                    model=os.getenv("Model"),
                    messages=msg
                )
    
    
                #//* save the response from the ai model in answer variable and also store in the list for the memory
                ans = response.choices[0].message.content
                msg.append(
                        {
                            "role":"AI",
                            "content":ans 
                        }
                    )
                return ans  #//* return the answer to the main file where this function is called









# //* Create a beautiful terminal console
custom_theme = Theme({
    "info": "bold cyan",
    "success": "bold green",
    "question": "bold yellow",
    "error": "bold red"
})
console = Console(theme=custom_theme)


load_dotenv()  # load the data from .env file


# //* the process of communication with ai model(ollama)
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)
 

# //*  Welcome screen
console.print(
    Panel(
        "[bold cyan]AI ASSISTANT[/bold cyan]\n"
        "[dim]Powered by Python + Ollama[/dim]",
        border_style="cyan",
        box=box.DOUBLE,
        padding=(1, 4)
    )
)

#  //* different behaviors for the ai model based on the user choice
roles = {
    "1": "You are a friendly school teacher. Explain every concept using simple language and real-life examples.",

    "2": "You are a senior Python developer. Explain programming concepts clearly and always include Python examples.",

    "3": "You are an experienced travel guide. Recommend places, food, transportation and travel tips.",

    "4": "You are a motivational coach. Encourage the user and give practical advice with a positive attitude.",

    "5": "You are a professional interviewer. Ask one interview question at a time and provide feedback after each answer."
}


print("\nChoose Your Assistant\n")

print("1. Teacher")
print("2. Python Expert")
print("3. Travel Guide")
print("4. Motivational Coach")
print("5. Interviewer")

choice = input("\nEnter your choice : ")


# //* basic prompt that help ai to behave like that and the memory of the ai model is stored in this msg list
msg=[
    {
        "role":"system",
        "content": roles.get(choice, "You are a helpful assistant.")
    }
] #//* this is use to give memory to the ai model



#//* ask the user for their question
console.print("\n[info]What is your question?[/info]")
question = Prompt.ask("[question]You[/question]", default="exit")


#//* this will help to ask multpile questions to the ai model until the user type exit
while question.lower()!= "exit":
    

    #//* bassically this is loading animation 
    with console.status("[bold cyan]AI is thinking...[/bold cyan]", spinner="dots"):

        answer=execute_tool(question)  #//* check if the question matches any of the tools or not 

        question=read_file_content(question)  #//* check if the question is about reading a file or not


        #//* If no tool matches the question, send it to the AI model
        if answer is None:  
                answer = ai_model(question)
            
            

        


    
#//* print the response 
    console.print(
        Panel(
            Markdown(answer or "No response received."),
            title="[bold green]AI Response[/bold green]",
            border_style="green",
            box=box.ROUNDED,
            padding=(1, 2)
        )
    )


   
#//* ask if there is any other question from the user pr not 
    console.print("\n[info]What is your question?[/info]")
    question = Prompt.ask("[question]You[/question]", default="exit")


 


