# ============================================================
# Chapter 06: Inline & Quick Chat Exercises
# ============================================================
# EXERCISES:
#
# Exercise 1 — Inline Chat (Ctrl+I):
#   Select the sort_tasks function below, press Ctrl+I,
#   and ask: "Add support for reverse sorting and sorting by multiple fields"
#
# Exercise 2 — Inline Chat:
#   Select the search_tasks function, press Ctrl+I,
#   and ask: "Make this case-insensitive and support regex patterns"
#
# Exercise 3 — Quick Chat (Ctrl+Shift+Alt+L):
#   Ask: "What's the time complexity of the sort_tasks function?"
# ============================================================

from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Task:
    title: str
    priority: int = 3
    completed: bool = False
    tags: list[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.now)


def sort_tasks(tasks: list[Task], sort_by: str = "priority") -> list[Task]:
    """Sort tasks by a given field.
    
    EXERCISE: Select this function, press Ctrl+I, and ask Copilot
    to add support for reverse sorting and multiple sort fields.
    """
    if sort_by == "priority":
        return sorted(tasks, key=lambda t: t.priority)
    elif sort_by == "title":
        return sorted(tasks, key=lambda t: t.title.lower())
    elif sort_by == "created_at":
        return sorted(tasks, key=lambda t: t.created_at)
    else:
        return tasks


def search_tasks(tasks: list[Task], query: str) -> list[Task]:
    """Search tasks by title.
    
    EXERCISE: Select this function, press Ctrl+I, and ask Copilot
    to make it case-insensitive and support regex patterns.
    """
    return [t for t in tasks if query in t.title]


def display_tasks(tasks: list[Task]) -> None:
    """Display tasks in a formatted table."""
    if not tasks:
        print("No tasks found.")
        return
    print(f"{'Status':<8} {'Pri':<5} {'Title':<30} {'Tags'}")
    print("-" * 65)
    for task in tasks:
        status = "✓" if task.completed else "○"
        tags = ", ".join(task.tags) if task.tags else "-"
        print(f"  {status:<6} P{task.priority:<4} {task.title:<30} {tags}")


if __name__ == "__main__":
    tasks = [
        Task("Set up Copilot", priority=1, tags=["setup"]),
        Task("Learn inline suggestions", priority=2, tags=["learning"]),
        Task("Practice chat features", priority=2, tags=["learning", "chat"]),
        Task("Build a project", priority=3, tags=["project"]),
        Task("Review code", priority=4, tags=["review"]),
    ]
    tasks[0].completed = True

    print("All Tasks (by priority):")
    display_tasks(sort_tasks(tasks, "priority"))

    print("\nSearch for 'Learn':")
    display_tasks(search_tasks(tasks, "Learn"))
