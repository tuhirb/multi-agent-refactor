def get_system_prompt():
    with open("prompts/executor.txt") as f:
        return f.read()

def call_executor(client, plan, instructions, console):
    from agents.base import call_agent_with_tools
    messages = [{"role": "user", "content": f"Instructions:\n{instructions}\n\nPlan:\n{plan}"}]
    return call_agent_with_tools(
        client, "executor", get_system_prompt(),
        messages, console, max_tokens=2048
    )

def call_executor_revision(client, plan, original_output, review, console):
    from agents.base import call_agent_with_tools
    messages = [{"role": "user", "content": f"Your previous output:\n{original_output}\n\nReviewer feedback:\n{review}\n\nRevise your output addressing all issues. Produce the complete revised output."}]
    return call_agent_with_tools(
        client, "executor", get_system_prompt(),
        messages, console, max_tokens=2048
    )