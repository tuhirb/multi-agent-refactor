import anthropic
from rich.console import Console
from rich.rule import Rule
from rich import box
from rich.table import Table

from agents.orchestrator import call_orchestrator
from agents.planner import call_planner
from agents.executor import call_executor, call_executor_revision
from agents.reviewer import call_reviewer
from tools.files import save_output

console = Console()
client = anthropic.Anthropic()

def run_multi_agent(task):
    console.print()
    console.rule("[bold]Multi-Agent System[/bold]")
    console.print(f"[dim]Task:[/dim] [bold]{task}[/bold]")
    console.print("[dim]Agents: Orchestrator → Planner → Executor → Reviewer[/dim]\n")

    table = Table(box=box.SIMPLE, show_header=False)
    table.add_column("Agent", style="dim")
    table.add_column("Role")
    table.add_row("Orchestrator", "Manages the team, coordinates workflow")
    table.add_row("Planner",      "Breaks task into actionable steps")
    table.add_row("Executor",     "Carries out the plan, produces output")
    table.add_row("Reviewer",     "Critiques output, requests improvements")
    console.print(table)

    console.rule("[bold]Round 1[/bold]")

    orch_history = [{"role": "user", "content": f"New task:\n\n{task}\n\nBegin by briefing the Planner."}]
    orch_response1 = call_orchestrator(client, orch_history, console)

    plan = call_planner(client, orch_response1, console)

    orch_history.append({"role": "assistant", "content": orch_response1})
    orch_history.append({"role": "user", "content": f"Planner produced:\n\n{plan}\n\nNow brief the Executor."})
    orch_response2 = call_orchestrator(client, orch_history, console)

    output = call_executor(client, plan, orch_response2, console)
    review = call_reviewer(client, task, output, console)

    needs_revision = "NEEDS REVISION" in review.upper()
    final_output = output

    if needs_revision:
        console.rule("[bold]Round 2 — Revision[/bold]")
        console.print("[yellow]Reviewer requested changes — Executor revising...[/yellow]")
        final_output = call_executor_revision(client, plan, output, review, console)
        call_reviewer(client, task, final_output, console)
        console.print("[green]Revision complete.[/green]")
    else:
        console.print("\n[green]✓ Reviewer approved — no revision needed[/green]")

    console.rule("[bold]Final Output[/bold]")
    from rich.panel import Panel
    console.print(Panel(
        final_output,
        title="[bold green]Completed Work[/bold green]",
        border_style="green",
        padding=(1, 2)
    ))

    filename = save_output(task, plan, output, review, final_output)
    console.print(f"\n[green]Saved to:[/green] [bold]{filename}[/bold]")
    console.print(f"[dim]Revision cycle: {'Yes' if needs_revision else 'No'}[/dim]\n")