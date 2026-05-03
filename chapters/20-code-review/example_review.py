# ============================================================
# Chapter 20: Code Review Demo — Find the Issues!
# ============================================================
# EXERCISE:
# This file contains several INTENTIONAL issues.
# 1. Select all the code and ask Copilot to review it
#    in Chat: "Review this code for bugs and improvements"
# 2. See which issues Copilot catches
# 3. Fix the issues and use Copilot to generate a commit message
#
# Known issues to find:
# - Security vulnerability (SQL injection)
# - Missing error handling
# - Performance issue (N+1 query pattern)
# - Type inconsistency
# - Resource leak
# ============================================================

import sqlite3
from typing import Optional


class UserRepository:
    """Repository for user operations — contains intentional issues."""

    def __init__(self, db_path: str):
        self.db_path = db_path
        # Issue 1: Connection opened but never properly managed
        self.conn = sqlite3.connect(db_path)

    def find_user_by_name(self, name: str) -> Optional[dict]:
        """Find a user by name.
        
        ISSUE: SQL injection vulnerability!
        """
        cursor = self.conn.cursor()
        # BAD: String formatting in SQL query — SQL injection!
        query = f"SELECT * FROM users WHERE name = '{name}'"
        cursor.execute(query)
        row = cursor.fetchone()
        if row:
            return {"id": row[0], "name": row[1], "email": row[2]}
        return None

    def get_all_users_with_tasks(self) -> list[dict]:
        """Get all users with their task counts.
        
        ISSUE: N+1 query problem — fires a query per user.
        """
        cursor = self.conn.cursor()
        cursor.execute("SELECT id, name FROM users")
        users = cursor.fetchall()

        result = []
        for user_id, name in users:
            # BAD: One query per user — should be a JOIN
            cursor.execute(
                f"SELECT COUNT(*) FROM tasks WHERE assignee_id = {user_id}"
            )
            count = cursor.fetchone()[0]
            result.append({"name": name, "task_count": count})
        return result

    def update_user_email(self, user_id, new_email):
        """Update a user's email.
        
        ISSUE: No validation, no error handling, inconsistent types.
        """
        # BAD: No email validation
        # BAD: No try/except for database errors
        # BAD: user_id type not enforced (could be str or int)
        cursor = self.conn.cursor()
        cursor.execute(
            f"UPDATE users SET email = '{new_email}' WHERE id = {user_id}"
        )
        self.conn.commit()

    def export_users(self, filepath: str) -> None:
        """Export all users to a file.
        
        ISSUE: Resource leak — file handle not properly closed.
        """
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM users")
        
        # BAD: File opened but not in a context manager
        f = open(filepath, "w")
        for row in cursor.fetchall():
            f.write(f"{row[0]},{row[1]},{row[2]}\n")
        # BAD: f.close() missing — resource leak!

    def delete_user(self, user_id: int) -> bool:
        """Delete a user.
        
        ISSUE: No cascading delete, no existence check.
        """
        cursor = self.conn.cursor()
        # BAD: Doesn't check if user exists first
        # BAD: Doesn't handle related tasks (foreign key)
        cursor.execute(f"DELETE FROM users WHERE id = {user_id}")
        self.conn.commit()
        # BAD: Always returns True even if no rows affected
        return True


def calculate_project_health(tasks: list[dict]) -> str:
    """Calculate project health score.

    ISSUE: Division by zero possible, magic numbers.
    """
    total = len(tasks)
    completed = sum(1 for t in tasks if t["status"] == "completed")
    overdue = sum(1 for t in tasks if t.get("overdue", False))
    
    # BAD: Division by zero if total is 0
    completion_rate = completed / total
    overdue_rate = overdue / total

    # BAD: Magic numbers — what do 0.8 and 0.2 represent?
    if completion_rate > 0.8 and overdue_rate < 0.2:
        return "healthy"
    elif completion_rate > 0.5:
        return "at_risk"
    else:
        return "critical"


if __name__ == "__main__":
    print("This file is designed for code review practice.")
    print("Select the code and ask Copilot: 'Review this for bugs'")
    print("Then fix the issues and generate a commit message!")
