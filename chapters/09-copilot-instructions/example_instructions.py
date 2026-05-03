# ============================================================
# Chapter 09: Copilot Instructions — See Rules in Action
# ============================================================
# EXERCISE:
# 1. Read .github/copilot-instructions.md in this chapter folder
# 2. Open Copilot Chat and ask it to write new functions
# 3. Observe how Copilot follows the instruction rules:
#    - Type hints on all parameters and returns
#    - Google-style docstrings with Args/Returns/Raises
#    - snake_case naming, list comprehensions
#    - Input validation and specific exceptions
#
# TRY THESE PROMPTS:
# - "Add a function to filter tasks by date range"
# - "Add a function to export tasks to CSV format"
# - "Write pytest tests for the TaskStats class"
# ============================================================

from dataclasses import dataclass


@dataclass
class TaskRecord:
    """A task record with metadata.
    
    Args:
        title: The task title (non-empty string).
        priority: Priority level from 1 (highest) to 5 (lowest).
        completed: Whether the task is done.
    
    Example:
        >>> task = TaskRecord(title="Learn Copilot", priority=1)
        >>> task.completed
        False
    """
    title: str
    priority: int = 3
    completed: bool = False


class TaskStats:
    """Calculate statistics for a collection of tasks.
    
    Example:
        >>> stats = TaskStats([TaskRecord("A", 1), TaskRecord("B", 2, True)])
        >>> stats.completion_rate()
        50.0
    """

    def __init__(self, tasks: list[TaskRecord]) -> None:
        """Initialize with a list of task records.
        
        Args:
            tasks: List of TaskRecord objects to analyze.
            
        Raises:
            TypeError: If tasks is not a list.
        """
        if not isinstance(tasks, list):
            raise TypeError(f"Expected list, got {type(tasks).__name__}")
        self.tasks = tasks

    def completion_rate(self) -> float:
        """Calculate the percentage of completed tasks.
        
        Returns:
            Completion rate as a float between 0.0 and 100.0.
            Returns 0.0 if there are no tasks.
        """
        if not self.tasks:
            return 0.0
        completed_count = sum(1 for t in self.tasks if t.completed)
        return (completed_count / len(self.tasks)) * 100

    def average_priority(self) -> float:
        """Calculate the average priority of all tasks.
        
        Returns:
            Average priority as a float.
            
        Raises:
            ValueError: If there are no tasks.
        """
        if not self.tasks:
            raise ValueError("Cannot calculate average of empty task list")
        return sum(t.priority for t in self.tasks) / len(self.tasks)

    # EXERCISE: Ask Copilot to add these methods:
    # - tasks_by_priority(priority: int) -> list[TaskRecord]
    # - most_common_priority() -> int
    # - completion_summary() -> dict[str, int]
    # Watch how Copilot follows the instruction rules!


if __name__ == "__main__":
    tasks = [
        TaskRecord("Set up environment", 1, True),
        TaskRecord("Learn inline suggestions", 2, True),
        TaskRecord("Master Chat View", 2, False),
        TaskRecord("Study context references", 3, False),
        TaskRecord("Practice instructions", 3, False),
    ]
    
    stats = TaskStats(tasks)
    print(f"Completion rate: {stats.completion_rate():.1f}%")
    print(f"Average priority: {stats.average_priority():.1f}")
