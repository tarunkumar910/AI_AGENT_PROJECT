
import asyncio

from mcp_client import (
    connect,
    disconnect,
    discover_tools
)

from Planner import ai_planner
from executor import execute_action
from loop import run_agent_loop
from answer import format_answer
from memory import create_database

# Rich imports for terminal UI
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.theme import Theme
from rich import box


# Custom terminal theme
custom_theme = Theme({
    "info": "cyan",
    "success": "bold green",
    "question": "bold yellow",
    "error": "bold red",
    "highlight": "bold magenta"
})

console = Console(theme=custom_theme)


async def main():

    #! create databse 
    create_database()

    # Welcome screen
    console.print(
        Panel(
            "[bold cyan]AGENTIC AI ASSISTANT[/bold cyan]\n"
            "[white]Powered by Python + Ollama + MCP[/white]\n\n"
            "[dim]Plan • Execute • Observe • Respond[/dim]",
            title="[bold green]AI SYSTEM[/bold green]",
            subtitle="[dim]Initializing Agent[/dim]",
            border_style="cyan",
            box=box.DOUBLE,
            padding=(1, 3)
        )
    )

    client = await connect() #! This will connect to the State Agent and help to keep record of the multiple action 

    #! Find all tool form the MCP server
    tools = await discover_tools(
        client
    )

    console.print("\n[bold cyan]Available MCP Tools[/bold cyan]")

    table = Table(
        box=box.ROUNDED,
        border_style="bright_blue",
        header_style="bold white",
        show_lines=True
    )

    table.add_column("No.", style="dim", justify="center")
    table.add_column("Tool Name", style="bold green")
    table.add_column("Status", style="cyan")

    for index, tool in enumerate(tools, start=1):
        table.add_row(
            str(index),
            tool.name,
            "Available"
        )

    console.print(table)

    #! take user Question/Input
    user_request = console.input(
        "\n[bold yellow]You[/bold yellow] [cyan]➜ [/cyan]"
    )


    # Display user request
    console.print(
        Panel(
            user_request,
            title="[bold yellow]Your Request[/bold yellow]",
            border_style="yellow",
            box=box.ROUNDED
        )
    )


    #! call the loop to find the action from the user input then run them one by one and fomrat the answer ALl with the help Of AI 
    with console.status(
        "[bold cyan]Agent is planning and executing tasks...[/bold cyan]",
        spinner="dots"
    ):
        state = await run_agent_loop(
            user_request,
            ai_planner,
            execute_action,
            format_answer,
            tools,
            client
        )


    console.print(
        "\n[bold green]✓ Agent Execution Completed[/bold green]"
    )

    console.print("\n[bold cyan]Final Answer[/bold cyan]")

    # Display final answer using Markdown
    console.print(
        Panel(
            Markdown(str(state["final_answer"])),
            title="[bold green]AI RESPONSE[/bold green]",
            border_style="green",
            box=box.DOUBLE,
            padding=(1, 2)
        )
    )


    #! Disconnect the MCP Server after execution of all tool that.
    await disconnect(client)

    console.print(
        Panel(
            "[bold green]MCP Server Disconnected Successfully[/bold green]\n"
            "[dim]Agent session completed.[/dim]",
            border_style="green",
            box=box.ROUNDED
        )
    )


if __name__ == "__main__":
    asyncio.run(main())
