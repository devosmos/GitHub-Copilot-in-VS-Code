# ============================================================
# Chapter 08: Vision & Image Context — UI Mockup Exercise
# ============================================================
# INSTRUCTIONS:
# 1. Run this file: python example_ui_mockup.py
# 2. Screenshot the terminal output
# 3. Paste the screenshot into Copilot Chat
# 4. Ask: "Improve this UI — add colors, better alignment,
#          and a progress bar for each task's priority"
#
# BONUS: Draw a simple UI sketch on paper, photograph it,
#        and ask Copilot to generate Python Tkinter code for it
# ============================================================


def render_task_dashboard(tasks: list[dict]) -> str:
    """Render a simple text-based task dashboard."""
    width = 60
    lines = []
    
    # Header
    lines.append("┌" + "─" * width + "┐")
    lines.append("│" + " TASK DASHBOARD ".center(width) + "│")
    lines.append("├" + "─" * width + "┤")
    
    # Stats row
    total = len(tasks)
    done = sum(1 for t in tasks if t["completed"])
    pending = total - done
    stats = f"Total: {total}  |  Done: {done}  |  Pending: {pending}"
    lines.append("│ " + stats.ljust(width - 1) + "│")
    lines.append("├" + "─" * width + "┤")
    
    # Tasks
    for task in tasks:
        icon = "✓" if task["completed"] else "○"
        priority = "!" * task["priority"]
        line = f" {icon} [{priority:<5}] {task['title']}"
        lines.append("│" + line.ljust(width) + "│")
    
    # Footer
    lines.append("└" + "─" * width + "┘")
    return "\n".join(lines)


if __name__ == "__main__":
    sample_tasks = [
        {"title": "Set up GitHub Copilot", "priority": 1, "completed": True},
        {"title": "Learn inline suggestions", "priority": 2, "completed": True},
        {"title": "Master Chat View", "priority": 2, "completed": False},
        {"title": "Practice context references", "priority": 3, "completed": False},
        {"title": "Explore vision features", "priority": 3, "completed": False},
        {"title": "Study custom instructions", "priority": 4, "completed": False},
    ]
    
    print(render_task_dashboard(sample_tasks))
    
    # EXERCISE: Screenshot this output and paste into Copilot Chat
    # Ask it to suggest improvements and generate enhanced code
