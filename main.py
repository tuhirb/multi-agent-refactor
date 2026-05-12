from rich.console import Console
from rich.prompt import Prompt
from rich.rule import Rule
from agent import run_multi_agent

console = Console()

if __name__ == "__main__":
    console.print()
    console.rule("[bold]Multi-Agent System[/bold]")
    console.print("[dim]A team of AI agents that collaborate to complete your task[/dim]\n")

    examples = [
        "Write a Python function that scrapes a webpage and returns all links",
        "Create a 5-day meal plan for someone trying to lose weight",
        "Write a cold email to a potential investor for an AI startup",
        "Research the best Python web scraping libraries and write a comparison guide",
    ]
    console.print("[dim]Example tasks:[/dim]")
    for e in examples:
        console.print(f"  [dim]→ {e}[/dim]")
    console.print()

    task = Prompt.ask("[bold]Your task[/bold]")
    if task.strip():
        run_multi_agent(task.strip())