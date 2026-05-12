import json
from rich.panel import Panel
from tools.registry import TOOL_DEFINITIONS, execute_tool

AGENT_STYLES = {
    "orchestrator": ("bold blue",   "Orchestrator"),
    "planner":      ("bold cyan",   "Planner"),
    "executor":     ("bold green",  "Executor"),
    "reviewer":     ("bold yellow", "Reviewer"),
}

def call_agent_with_tools(client, agent_name, system, messages, console, max_tokens=2048):
    style, label = AGENT_STYLES[agent_name]
    console.print(f"\n[{style}]{label} is thinking...[/{style}]")
    step = 0

    while True:
        step += 1
        response = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=max_tokens,
            system=system,
            tools=TOOL_DEFINITIONS,
            messages=messages
        )

        if response.stop_reason == "end_turn":
            result = ""
            for block in response.content:
                if hasattr(block, "text"):
                    result = block.text
            console.print(Panel(
                result,
                title=f"[{style}]{label}[/{style}]",
                border_style=style.split()[-1],
                padding=(1, 2)
            ))
            return result

        if response.stop_reason == "tool_use":
            tool_calls = [b for b in response.content if b.type == "tool_use"]
            messages.append({"role": "assistant", "content": response.content})

            tool_results = []
            for tc in tool_calls:
                console.print(f"  [dim]{label} using:[/dim] [{style}]{tc.name}[/{style}] — {list(tc.input.values())[0][:60]}")
                result = execute_tool(tc.name, tc.input)
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": tc.id,
                    "content": json.dumps(result)
                })
            messages.append({"role": "user", "content": tool_results})

        if step > 10:
            break

    return f"{label} exceeded max steps"