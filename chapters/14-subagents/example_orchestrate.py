# ============================================================
# Chapter 14: Subagents — Multi-Agent Project Structure
# ============================================================
# This file shows a project structured for multi-agent work.
# 
# EXERCISE:
# 1. Review db-admin.agent.md in this folder
# 2. In Agent mode, ask Copilot:
#    "I need a task management feature with:
#     - Database schema for tasks, users, and projects
#     - REST API endpoints for CRUD operations
#     - Test suite for all endpoints
#    Plan the work and delegate to specialists."
#
# 3. Observe how the agent orchestrates the work:
#    - It may invoke the DB Admin agent for schema design
#    - Then build API endpoints using the schema
#    - Finally create tests for the endpoints
# ============================================================

# ── This is what a parent agent might orchestrate: ──

# Step 1: DB Admin subagent produces this ─────────────────

from dataclasses import dataclass, field
from datetime import datetime
from uuid import uuid4


@dataclass
class Project:
    """Database model for projects — designed by DB Admin agent."""
    id: str = field(default_factory=lambda: str(uuid4()))
    name: str = ""
    description: str = ""
    owner_id: str = ""
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)
    is_deleted: bool = False


@dataclass  
class TaskItem:
    """Database model for tasks — designed by DB Admin agent."""
    id: str = field(default_factory=lambda: str(uuid4()))
    title: str = ""
    description: str = ""
    priority: int = 3
    status: str = "pending"  # pending, in_progress, completed
    project_id: str = ""
    assignee_id: str = ""
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)
    is_deleted: bool = False


# Step 2: API Agent builds on the schema ──────────────────

class TaskAPI:
    """API endpoints — built by API Agent using DB schema."""
    
    def __init__(self):
        self.tasks: dict[str, TaskItem] = {}
    
    def create_task(self, title: str, project_id: str, 
                    priority: int = 3) -> TaskItem:
        """Create a new task in a project."""
        task = TaskItem(
            title=title,
            project_id=project_id,
            priority=priority,
        )
        self.tasks[task.id] = task
        return task
    
    def get_task(self, task_id: str) -> TaskItem | None:
        """Get a task by ID (respects soft delete)."""
        task = self.tasks.get(task_id)
        if task and not task.is_deleted:
            return task
        return None
    
    def update_task(self, task_id: str, **kwargs) -> TaskItem | None:
        """Update task fields."""
        task = self.get_task(task_id)
        if not task:
            return None
        for key, value in kwargs.items():
            if hasattr(task, key):
                setattr(task, key, value)
        task.updated_at = datetime.now()
        return task
    
    def delete_task(self, task_id: str) -> bool:
        """Soft-delete a task."""
        task = self.get_task(task_id)
        if task:
            task.is_deleted = True
            task.updated_at = datetime.now()
            return True
        return False
    
    def list_tasks(self, project_id: str) -> list[TaskItem]:
        """List all active tasks for a project."""
        return [
            t for t in self.tasks.values()
            if t.project_id == project_id and not t.is_deleted
        ]


# Step 3: Test Agent creates tests ────────────────────────

def test_create_task():
    api = TaskAPI()
    task = api.create_task("Test task", "proj-1", priority=1)
    assert task.title == "Test task"
    assert task.priority == 1
    assert task.status == "pending"


def test_soft_delete():
    api = TaskAPI()
    task = api.create_task("To delete", "proj-1")
    assert api.delete_task(task.id) == True
    assert api.get_task(task.id) is None  # Soft deleted


def test_list_tasks():
    api = TaskAPI()
    api.create_task("Task 1", "proj-1")
    api.create_task("Task 2", "proj-1")
    api.create_task("Task 3", "proj-2")  # Different project
    assert len(api.list_tasks("proj-1")) == 2


if __name__ == "__main__":
    # Run the demo
    api = TaskAPI()
    task = api.create_task("Build feature", "project-alpha", priority=1)
    print(f"Created: {task.title} (ID: {task.id[:8]}...)")
    
    api.update_task(task.id, status="in_progress")
    print(f"Status: {api.get_task(task.id).status}")
    
    # Run inline tests
    test_create_task()
    test_soft_delete()
    test_list_tasks()
    print("\n✓ All tests passed!")
