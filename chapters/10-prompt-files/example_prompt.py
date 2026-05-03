# ============================================================
# Chapter 10: Prompt Files — Flask API Example
# ============================================================
# This file demonstrates the KIND of code that the
# scaffold-api.prompt.md template generates.
#
# EXERCISE:
# 1. Review scaffold-api.prompt.md in this folder
# 2. In Copilot Chat, enable prompt files:
#    Setting: "chat.promptFiles": true
# 3. Type /scaffold-api in Chat
# 4. Ask it to create a /api/tasks endpoint
# 5. Compare the generated code with this example
# ============================================================

import logging
from typing import Any

# Simulating Flask-like structure for demonstration
# (In a real project, you'd use: from flask import Flask, request, jsonify)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class APIResponse:
    """Standard API response builder."""

    @staticmethod
    def success(data: Any = None, message: str = "OK", status_code: int = 200) -> dict:
        """Create a success response.

        Args:
            data: The response payload.
            message: A human-readable message.
            status_code: HTTP status code.

        Returns:
            A dictionary with status, data, message, and code.
        """
        return {
            "status": "success",
            "data": data,
            "message": message,
            "code": status_code,
        }

    @staticmethod
    def error(message: str = "An error occurred", status_code: int = 400) -> dict:
        """Create an error response.

        Args:
            message: A human-readable error message.
            status_code: HTTP status code.

        Returns:
            A dictionary with status, data (None), message, and code.
        """
        return {
            "status": "error",
            "data": None,
            "message": message,
            "code": status_code,
        }


class TaskEndpoint:
    """Handles /api/tasks endpoint logic.
    
    This is the kind of code the scaffold-api prompt generates.
    Notice: type hints, docstrings, input validation, error handling,
    logging, and standard response format.
    """

    def __init__(self):
        self.tasks: list[dict] = []
        self.next_id: int = 1

    def get_tasks(self, priority_filter: int | None = None) -> dict:
        """List all tasks, optionally filtered by priority.

        Args:
            priority_filter: If provided, only return tasks with this priority.

        Returns:
            API response with list of tasks.
        """
        logger.info("GET /api/tasks — priority_filter=%s", priority_filter)
        try:
            if priority_filter is not None:
                filtered = [t for t in self.tasks if t["priority"] == priority_filter]
                return APIResponse.success(data=filtered)
            return APIResponse.success(data=self.tasks)
        except Exception as e:
            logger.error("Error fetching tasks: %s", e, exc_info=True)
            return APIResponse.error("Internal server error", 500)

    def create_task(self, data: dict) -> dict:
        """Create a new task.

        Args:
            data: Dictionary with 'title' (str) and optional 'priority' (int 1-5).

        Returns:
            API response with the created task.

        Raises:
            ValueError: If title is missing or priority is out of range.
        """
        logger.info("POST /api/tasks — data=%s", data)
        try:
            # Input validation
            if not isinstance(data, dict):
                return APIResponse.error("Request body must be a JSON object", 400)

            title = data.get("title")
            if not title or not isinstance(title, str):
                return APIResponse.error("'title' is required and must be a string", 400)

            priority = data.get("priority", 3)
            if not isinstance(priority, int) or not (1 <= priority <= 5):
                return APIResponse.error("'priority' must be an integer between 1 and 5", 400)

            # Create task
            task = {
                "id": self.next_id,
                "title": title.strip(),
                "priority": priority,
                "completed": False,
            }
            self.tasks.append(task)
            self.next_id += 1

            return APIResponse.success(data=task, message="Task created", status_code=201)

        except Exception as e:
            logger.error("Error creating task: %s", e, exc_info=True)
            return APIResponse.error("Internal server error", 500)


if __name__ == "__main__":
    api = TaskEndpoint()

    # Create some tasks
    print(api.create_task({"title": "Learn prompt files", "priority": 1}))
    print(api.create_task({"title": "Build prompt library", "priority": 2}))
    print(api.create_task({"title": "Share with team"}))  # default priority

    # List tasks
    print("\nAll tasks:", api.get_tasks())

    # Filter by priority
    print("\nPriority 1:", api.get_tasks(priority_filter=1))

    # Test validation
    print("\nMissing title:", api.create_task({"priority": 2}))
    print("Bad priority:", api.create_task({"title": "Test", "priority": 99}))
