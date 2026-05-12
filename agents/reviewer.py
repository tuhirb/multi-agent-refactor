def get_system_prompt():
    with open("prompts/reviewer.txt") as f:
        return f.read()

def call_reviewer(client, task, output, console):
    from agents.base import call_agent_with_tools
    messages = [{"role": "user", "content": f"Original task: {task}\n\nOutput to review:\n\n{output}"}]
    return call_agent_with_tools(
        client, "reviewer", get_system_prompt(),
        messages, console, max_tokens=1024
    )