# ============================================================
# Chapter 15: Background Agents — TODO-Driven Development
# ============================================================
# EXERCISE:
# Background agents can pick up TODO comments assigned to copilot.
# This file contains TODOs that describe work for a background agent.
#
# In a real workflow:
# 1. Write TODO comments describing the work needed
# 2. Assign them to @copilot
# 3. Commit and push the file
# 4. A background agent picks up the TODOs
# 5. It creates a branch, implements the changes, and commits
# 6. You review the resulting diff
#
# TRY: Open Chat in Agent mode and paste these TODOs to
#      simulate what a background agent would do.
# ============================================================

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """A task in the task management system."""
    id: int
    title: str
    description: str = ""
    priority: int = 3
    status: str = "pending"
    assignee: Optional[str] = None
    due_date: Optional[datetime] = None
    created_at: datetime = field(default_factory=datetime.now)
    tags: list[str] = field(default_factory=list)


class TaskManager:
    """Manages tasks for a team."""

    def __init__(self):
        self.tasks: list[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, **kwargs) -> Task:
        """Add a new task."""
        task = Task(id=self._next_id, title=title, **kwargs)
        self.tasks.append(task)
        self._next_id += 1
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a task by ID."""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    # TODO(@copilot): Add a method `assign_task(task_id, assignee)` that
    # assigns a task to a team member. Validate that the task exists.
    # If already assigned, update the assignee. Log the assignment.

    # TODO(@copilot): Add a method `get_overdue_tasks()` that returns
    # all tasks where due_date is in the past and status != 'completed'.
    # Sort by due_date (most overdue first).

    # TODO(@copilot): Add a method `get_team_workload()` that returns
    # a dictionary mapping each assignee to their count of pending tasks.
    # Include an "unassigned" key for tasks without an assignee.

    # TODO(@copilot): Add a method `generate_report()` that returns
    # a formatted string report including:
    # - Total tasks, broken down by status
    # - Overdue task count
    # - Team workload distribution
    # - Top 5 highest priority pending tasks

    def list_tasks(self, status: Optional[str] = None) -> list[Task]:
        """List tasks, optionally filtered by status."""
        if status:
            return [t for t in self.tasks if t.status == status]
        return self.tasks.copy()


if __name__ == "__main__":
    tm = TaskManager()
    
    tm.add_task("Design database schema", priority=1, assignee="alice")
    tm.add_task("Build API endpoints", priority=1, assignee="bob")
    tm.add_task("Write documentation", priority=3)
    tm.add_task("Set up CI/CD", priority=2, assignee="alice")
    tm.add_task("Security audit", priority=2)
    
    print(f"Total tasks: {len(tm.list_tasks())}")
    print(f"Pending: {len(tm.list_tasks('pending'))}")
    
    # After the background agent implements the TODOs,
    # these should work:
    # print(tm.get_team_workload())
    # print(tm.generate_report())
