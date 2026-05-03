# ============================================================
# Chapter 16: Cloud Agents — Issue-Driven Development
# ============================================================
# EXERCISE:
# Imagine this file is in a GitHub repository.
# 
# 1. Write a GitHub Issue titled "Add pagination to task listing"
#    with this description:
#    
#    "Add cursor-based pagination to the `list_tasks` method in
#    TaskService. Use limit (default 20, max 100) and cursor 
#    (task ID) parameters. Return results with a next_cursor field.
#    Add tests for pagination edge cases."
#
# 2. In a real repo, you'd assign this issue to `copilot`
# 3. The cloud agent would create a branch and PR
# 4. For practice, try implementing it in Agent mode locally
# ============================================================

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """A task entity."""
    id: int
    title: str
    status: str = "pending"
    priority: int = 3
    created_at: datetime = field(default_factory=datetime.now)


@dataclass
class PaginatedResponse:
    """A paginated response wrapper."""
    items: list
    total: int
    limit: int
    next_cursor: Optional[int] = None
    has_more: bool = False


class TaskService:
    """Service layer for task operations.
    
    This is what a cloud agent would modify to add pagination.
    """

    def __init__(self):
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def create_task(self, title: str, priority: int = 3) -> Task:
        """Create a new task."""
        task = Task(id=self._next_id, title=title, priority=priority)
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def list_tasks(self, status: Optional[str] = None) -> list[Task]:
        """List all tasks, optionally filtered by status.
        
        CLOUD AGENT EXERCISE: A cloud coding agent would modify this
        to add cursor-based pagination:
        - Add `limit` parameter (default 20, max 100)
        - Add `cursor` parameter (last seen task ID)
        - Return PaginatedResponse instead of list
        """
        tasks = list(self._tasks.values())
        if status:
            tasks = [t for t in tasks if t.status == status]
        return sorted(tasks, key=lambda t: t.id)

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a task by ID."""
        return self._tasks.get(task_id)

    def update_status(self, task_id: int, status: str) -> Optional[Task]:
        """Update a task's status."""
        task = self.get_task(task_id)
        if task:
            task.status = status
        return task

    def get_stats(self) -> dict:
        """Get task statistics."""
        tasks = list(self._tasks.values())
        return {
            "total": len(tasks),
            "pending": sum(1 for t in tasks if t.status == "pending"),
            "completed": sum(1 for t in tasks if t.status == "completed"),
            "in_progress": sum(1 for t in tasks if t.status == "in_progress"),
        }


if __name__ == "__main__":
    service = TaskService()
    
    # Create sample tasks
    for i in range(1, 26):
        service.create_task(f"Task #{i}", priority=(i % 5) + 1)
    
    # Current: returns all 25 tasks
    all_tasks = service.list_tasks()
    print(f"Total tasks: {len(all_tasks)}")
    print(f"Stats: {service.get_stats()}")
    
    # After cloud agent adds pagination, this would work:
    # page1 = service.list_tasks(limit=10)
    # print(f"Page 1: {len(page1.items)} items, next_cursor={page1.next_cursor}")
    # page2 = service.list_tasks(limit=10, cursor=page1.next_cursor)
    # print(f"Page 2: {len(page2.items)} items")
