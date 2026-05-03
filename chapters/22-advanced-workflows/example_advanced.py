# ============================================================
# Chapter 22: Capstone — Full-Stack Task Manager
# ============================================================
# CAPSTONE EXERCISE:
# Use EVERY Copilot skill you've learned to complete this project.
#
# Instructions:
# 1. Use Agent mode to implement all TODO sections
# 2. Use /review to check the implementation
# 3. Ask Copilot to generate tests
# 4. Use terminal chat to run the tests
# 5. Generate a commit message for your changes
#
# Skills used:
# - Inline suggestions (autocomplete)
# - Chat (ask questions, review)
# - Agent mode (implement TODOs)
# - Context references (#file, #selection)
# - Copilot instructions (project style)
# - /review command
# - Smart commit messages
# - Terminal chat (run and debug)
# ============================================================

from dataclasses import dataclass, field
from datetime import datetime, timedelta
from enum import Enum
from typing import Optional, Protocol
import json
import logging

logger = logging.getLogger(__name__)


# ────────────────────────────────────────────────────────────
# Models
# ────────────────────────────────────────────────────────────

class Priority(Enum):
    CRITICAL = 1
    HIGH = 2
    MEDIUM = 3
    LOW = 4
    BACKLOG = 5


class Status(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    IN_REVIEW = "in_review"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    priority: Priority = Priority.MEDIUM
    status: Status = Status.PENDING
    assignee: Optional[str] = None
    tags: list[str] = field(default_factory=list)
    due_date: Optional[datetime] = None
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)

    def is_overdue(self) -> bool:
        """Check if the task is past its due date."""
        if self.due_date and self.status != Status.COMPLETED:
            return datetime.now() > self.due_date
        return False


# ────────────────────────────────────────────────────────────
# Repository Pattern — TODO: Implement
# ────────────────────────────────────────────────────────────

class TaskRepository(Protocol):
    """Repository interface for task storage."""

    def save(self, task: Task) -> Task: ...
    def find_by_id(self, task_id: int) -> Optional[Task]: ...
    def find_all(self, **filters) -> list[Task]: ...
    def delete(self, task_id: int) -> bool: ...


class InMemoryTaskRepository:
    """In-memory implementation of TaskRepository.
    
    TODO: Ask Agent mode to implement this class.
    It should store tasks in a dict and support filtering
    by status, priority, assignee, and tags.
    """

    def __init__(self):
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    # TODO: Implement save() — assign ID if new, update timestamp
    
    # TODO: Implement find_by_id()
    
    # TODO: Implement find_all() with optional filters
    
    # TODO: Implement delete()


# ────────────────────────────────────────────────────────────
# Service Layer — TODO: Implement
# ────────────────────────────────────────────────────────────

class TaskService:
    """Business logic for task management.
    
    TODO: Ask Agent mode to implement the methods below.
    Use Copilot instructions to enforce clean code style.
    """

    def __init__(self, repo: InMemoryTaskRepository):
        self.repo = repo

    # TODO: create_task(title, description, priority, assignee, tags, due_date) -> Task

    # TODO: transition_status(task_id, new_status) -> Task
    #   Rules: PENDING → IN_PROGRESS → IN_REVIEW → COMPLETED
    #   Any status → CANCELLED
    #   Cannot transition from COMPLETED or CANCELLED

    # TODO: assign_task(task_id, assignee) -> Task

    # TODO: get_dashboard() -> dict
    #   Returns: total, by_status counts, overdue count, by_priority counts

    # TODO: get_overdue_tasks() -> list[Task]


# ────────────────────────────────────────────────────────────
# Export / Reporting — TODO: Implement
# ────────────────────────────────────────────────────────────

class TaskReporter:
    """Generate reports from task data.
    
    TODO: Implement report generation methods.
    """

    def __init__(self, service: TaskService):
        self.service = service

    # TODO: to_json(filepath) — export all tasks as JSON

    # TODO: summary_report() -> str — text report with stats

    # TODO: priority_matrix() -> dict — group tasks by priority × status


# ────────────────────────────────────────────────────────────
# Main — Demo scaffold
# ────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════╗")
    print("║   Capstone: Task Manager — Implement with Copilot ║")
    print("╚══════════════════════════════════════════════════╝")
    print()
    print("Steps:")
    print("  1. Open Agent mode (Ctrl+Shift+I)")
    print("  2. Say: 'Implement all TODO sections in this file'")
    print("  3. Review each implementation")
    print("  4. Ask: '/review the implementation'")
    print("  5. Ask: 'Generate pytest tests for this module'")
    print("  6. Use terminal chat to run the tests")
    print("  7. Generate a commit message")
    print()
    print("🎓 Congratulations on completing the course!")
