from tools.registry import TOOL_DEFINITIONS, execute_tool

def get_system_prompt():
    with open("prompts/orchestrator.txt") as f:
        return f.read()

def call_orchestrator(client, messages, console, max_tokens=1024):
    from agents.base import call_agent_with_tools
    return call_agent_with_tools(
        client, "orchestrator", get_system_prompt(),
        messages, console, max_tokens
    )