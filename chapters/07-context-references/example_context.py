# ============================================================
# Chapter 07: Context & References — Main Module
# ============================================================
# EXERCISE:
# 1. Open this file AND example_helper.py side by side
# 2. In Chat View, type:
#    "Using #file:example_helper.py, add input validation
#     to all functions in #file:example_context.py"
# 3. Also try: "@workspace find all functions that handle tasks"
# ============================================================

from example_helper import validate_email, validate_priority, sanitize_text


class UserProfile:
    """A user profile that needs validation from the helper module."""

    def __init__(self, name: str, email: str):
        # EXERCISE: Ask Copilot to add validation using #file:example_helper.py
        self.name = name
        self.email = email
        self.tasks = []

    def add_task(self, title: str, priority: int = 3):
        """Add a task to the user's list."""
        # EXERCISE: Use the helper functions to validate inputs
        self.tasks.append({
            "title": title,
            "priority": priority,
            "completed": False,
        })

    def get_summary(self) -> dict:
        """Get a summary of the user's tasks."""
        total = len(self.tasks)
        completed = sum(1 for t in self.tasks if t["completed"])
        return {
            "user": self.name,
            "total_tasks": total,
            "completed": completed,
            "pending": total - completed,
            "completion_rate": f"{(completed / total * 100):.1f}%" if total > 0 else "N/A",
        }


if __name__ == "__main__":
    user = UserProfile("Alice", "alice@example.com")
    user.add_task("Learn context references", priority=1)
    user.add_task("Practice # references", priority=2)
    user.add_task("Master @ participants", priority=2)
    
    print(f"User: {user.name} ({user.email})")
    print(f"Summary: {user.get_summary()}")
