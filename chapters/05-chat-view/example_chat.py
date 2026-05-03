# ============================================================
# Chapter 05: Chat View — TaskManager Base Class
# ============================================================
# INSTRUCTIONS:
# 1. Open this file and the Chat View (Ctrl+Alt+I)
# 2. Ask Copilot: "Explain the TaskManager class"
# 3. Then ask: "Add a save_to_json method to TaskManager"
# 4. Follow up: "Now add a load_from_json class method"
# 5. Finally: "Add proper error handling to both methods"
# ============================================================

from datetime import datetime


class Task:
    """Represents a single task in the task manager."""

    def __init__(self, title: str, priority: int = 3):
        self.title = title
        self.priority = priority  # 1 (highest) to 5 (lowest)
        self.completed = False
        self.created_at = datetime.now()
        self.completed_at = None

    def complete(self):
        """Mark the task as completed."""
        self.completed = True
        self.completed_at = datetime.now()

    def __repr__(self):
        status = "✓" if self.completed else "○"
        return f"[{status}] (P{self.priority}) {self.title}"


class TaskManager:
    """Manages a collection of tasks."""

    def __init__(self):
        self.tasks: list[Task] = []

    def add_task(self, title: str, priority: int = 3) -> Task:
        """Add a new task and return it."""
        task = Task(title, priority)
        self.tasks.append(task)
        return task

    def complete_task(self, title: str) -> bool:
        """Mark a task as completed by title. Returns True if found."""
        for task in self.tasks:
            if task.title == title and not task.completed:
                task.complete()
                return True
        return False

    def get_pending(self) -> list[Task]:
        """Get all incomplete tasks, sorted by priority."""
        return sorted(
            [t for t in self.tasks if not t.completed],
            key=lambda t: t.priority,
        )

    def get_completed(self) -> list[Task]:
        """Get all completed tasks."""
        return [t for t in self.tasks if t.completed]

    # ─── CHAT EXERCISE ──────────────────────────────────
    # Use Copilot Chat to add these methods:
    # 1. save_to_json(filepath) — save all tasks to a JSON file
    # 2. load_from_json(filepath) — class method to load tasks
    # 3. Add error handling for file not found, invalid JSON, etc.
    # ─────────────────────────────────────────────────────


if __name__ == "__main__":
    tm = TaskManager()
    tm.add_task("Learn Copilot basics", priority=1)
    tm.add_task("Practice inline suggestions", priority=2)
    tm.add_task("Explore Chat View", priority=2)
    tm.add_task("Read documentation", priority=3)

    tm.complete_task("Learn Copilot basics")

    print("Pending Tasks:")
    for task in tm.get_pending():
        print(f"  {task}")

    print("\nCompleted Tasks:")
    for task in tm.get_completed():
        print(f"  {task}")
