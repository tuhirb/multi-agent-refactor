def get_system_prompt():
    with open("prompts/planner.txt") as f:
        return f.read()

def call_planner(client, orchestrator_brief, console):
    from agents.base import call_agent_with_tools
    messages = [{"role": "user", "content": f"Task brief:\n\n{orchestrator_brief}"}]
    return call_agent_with_tools(
        client, "planner", get_system_prompt(),
        messages, console, max_tokens=1024
    )