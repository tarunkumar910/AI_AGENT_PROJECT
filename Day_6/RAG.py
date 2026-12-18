#//! building the rag


from openai import OpenAI  # basicaly use for the communication with ai models
from dotenv import load_dotenv  # use to get data store in .env file
import os
#//* importing the tools that will be used in RAG
from  retriever import load_documents, retrieve
from test_embeding import create_embeddding
from similarity import cosine_similarity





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


#//! loading the document  in the dic
documents=load_documents()
documents_embedded=retrieve(documents)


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

    #! crerating embedded question then find the best socre after write the prompt
    question_embedded=create_embeddding(question)

    best_score=-1
    best_document=None

    for file_name,content in documents_embedded.items():
        score=cosine_similarity(content,question_embedded)

        if best_score<score:
            best_score=score
            best_document=file_name




    context=documents[best_document]
    
    prompt = f"""
    Answer the question using only
    the following information.

    Context:

    {context}

    Question:

    {question}
    """




    #! send the qeustion to the ai model and get the response
    with console.status("[bold cyan]AI is thinking...[/bold cyan]", spinner="dots"):
        response = client.chat.completions.create(
            model=os.getenv("Model"),

            messages=[
                {
                    "role": "user",
                    "content": prompt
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

    question = Prompt.ask("[question]You[/question]",default="exit")


