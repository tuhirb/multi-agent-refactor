from datetime import datetime

def save_output(task, plan, output, review, final_output):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"outputs/output_{timestamp}.md"

    import os
    os.makedirs("outputs", exist_ok=True)

    with open(filename, "w") as f:
        f.write(f"# Task: {task}\n\n")
        f.write(f"*Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}*\n\n")
        f.write("---\n\n")
        f.write("## Plan\n\n")
        f.write(plan + "\n\n")
        f.write("## Final Output\n\n")
        f.write(final_output + "\n\n")
        f.write("## Review\n\n")
        f.write(review + "\n\n")

    return filename