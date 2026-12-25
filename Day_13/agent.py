
from openai import OpenAI
from dotenv import load_dotenv
import asyncio
from Planner import ai_planner #! this will help to find the which tool is the best for the user request
from executor import execute_action
from loop import run_agent_loop

import os

# Rich Library
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich import box
from rich.markdown import Markdown
from rich.align import Align
from rich.rule import Rule


# Create Rich Console
console = Console()


#!list of all mcp server that will be executed by me agent 
servers = [
    "time-mcp-server/server.py",
   # "weather-mcp-server/server.py"
    "http://127.0.0.1:8000/mcp"
]


# Load configuration
load_dotenv()

# Create AI client
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)


#! import all the function form mcp client
from mcp_manger import (
    create_tool_registry,
    close_servers
)



def format_anwer(state):

    prompt = f"""
The user asked:

{state["user_request"]}

Actions performed:

{state["actions"]}

Observations:

{state["observation"]}

Answer the user naturally.

Do not mention internal planning.
Do not mention state.
Do not mention tools.
"""

    response = client.chat.completions.create(

        model=os.getenv("Model"),

        messages=[

            {
                "role": "user",
                "content": prompt
            }

        ]

    )

    return response.choices[0].message.content


#* all import connection from mcp server and run the import part of agent
async def main():

    # Welcome Screen
    console.clear()

    console.print(
        Panel(
            Align.center(
                Text.from_markup(
                    "[bold cyan]AI ASSISTANT[/bold cyan]\n"
                    "[dim]Powered by Python + Ollama + MCP[/dim]\n\n"
                    "[bold green]Your Intelligent Agent[/bold green]"
                )
            ),
            title="[bold yellow]WELCOME[/bold yellow]",
            subtitle="[dim]Agentic AI System[/dim]",
            border_style="cyan",
            box=box.DOUBLE,
            padding=(1, 4)
        )
    )

    #! step 1: Connect to the MCP server

    with console.status(
        "[bold cyan]Connecting to MCP Server...[/bold cyan]",
        spinner="dots"
    ):

       # mcp_client = await connect()
     clients, tool_registry = (
    await create_tool_registry(
        servers
    )
    )

     print(clients)

    console.print(
        "[bold green]✓[/bold green] Connected to MCP Server."
    )


    #* step 2: Discover all availabe toll

    with console.status(
        "[bold cyan]Discovering available tools...[/bold cyan]",
        spinner="dots"
    ):

       # tools = await discover_tools(mcp_client)
       tools = [
    entry["tool"]
    for entry in tool_registry.values()
    ]
       

    console.print()

    console.print(
        Rule("[bold cyan]AVAILABLE TOOLS[/bold cyan]")
    )

    tool_table = Table(
        box=box.ROUNDED,
        border_style="cyan",
        header_style="bold yellow"
    )

    tool_table.add_column("No.", justify="center", style="dim")
    tool_table.add_column("Tool Name", style="bold green")
    tool_table.add_column("Status", justify="center")

    for index, tool in enumerate(tools, start=1):

        tool_table.add_row(
            str(index),
            tool.name,
            "[green]Available[/green]"
        )

    console.print(tool_table)

    console.print(
        f"\n[dim]Total tools discovered: {len(tools)}[/dim]"
    )


    #! step 3: Planner take the user input(question). create tool descritpion and find the best tool

    #! take user question

    console.print()

    user_request = await asyncio.to_thread(
        console.input,
        "[bold cyan]You[/bold cyan] [bold white]❯ [/bold white]"
    )

    if not user_request.strip():

        console.print(
            Panel(
                "[yellow]No question provided. Exiting agent.[/yellow]",
                border_style="yellow"
            )
        )

        await close_servers(clients)
        return


    console.print()

    console.print(
        Rule("[bold magenta]AGENT EXECUTION[/bold magenta]")
    )


    #! find which tool is best suited

    try:

        with console.status(
            "[bold magenta]Agent is thinking and planning...[/bold magenta]",
            spinner="dots"
        ):

            state = await run_agent_loop(
                user_request,
                ai_planner,
                execute_action,
                format_anwer,
                tools,
                tool_registry
            )


        console.print()

        console.print(
            Rule("[bold green]FINAL ANSWER[/bold green]")
        )

        console.print(
            Panel(
                Markdown(state["final_answer"]),
                title="[bold green]AI ASSISTANT[/bold green]",
                border_style="green",
                box=box.ROUNDED,
                padding=(1, 2)
            )
        )

    finally:

        #! disconnet the mcp client

        await close_servers(clients)

        console.print(
            "\n[bold green]✓ MCP Client Disconnected[/bold green]"
        )

        console.print(
            Panel(
                Align.center(
                    "[bold cyan]Thank you for using AI Assistant![/bold cyan]"
                ),
                border_style="cyan",
                box=box.ROUNDED
            )
        )


#! this will run the main function of the program

if __name__ == "__main__":

    try:

        asyncio.run(main())

    except KeyboardInterrupt:

        console.print(
            "\n[bold yellow]Agent stopped by user.[/bold yellow]"
        )

    except Exception as e:

        console.print(
            Panel(
                f"[bold red]{str(e)}[/bold red]",
                title="[bold red]ERROR[/bold red]",
                border_style="red"
            )
        )
