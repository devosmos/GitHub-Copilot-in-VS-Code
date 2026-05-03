# ============================================================
# Chapter 17: MCP — Model Context Protocol Example
# ============================================================
# EXERCISE:
# 1. Review the mcp.json configuration in this folder
# 2. Run this file to create and populate a SQLite database
# 3. Configure the MCP server in VS Code (or use mcp.json)
# 4. In Agent mode, ask Copilot:
#    "Query the tasks database — show me all high-priority
#     tasks and generate a summary report"
# 5. The agent will use the MCP SQLite tool to query the DB
#
# NOTE: To use the SQLite MCP server, install:
#   pip install mcp-server-sqlite
# ============================================================

import sqlite3
import json
from datetime import datetime, timedelta
from pathlib import Path


def create_database(db_path: str = "tasks.db") -> None:
    """Create and populate the tasks database for MCP demo."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Create tables
    cursor.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            role TEXT DEFAULT 'developer'
        );
        
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            priority INTEGER DEFAULT 3 CHECK(priority BETWEEN 1 AND 5),
            status TEXT DEFAULT 'pending' CHECK(status IN ('pending', 'in_progress', 'completed', 'cancelled')),
            project_id INTEGER REFERENCES projects(id),
            assignee_id INTEGER REFERENCES users(id),
            due_date DATE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        
        CREATE TABLE IF NOT EXISTS task_comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task_id INTEGER REFERENCES tasks(id),
            user_id INTEGER REFERENCES users(id),
            comment TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)

    # Insert sample data
    users = [
        ("Alice Chen", "alice@example.com", "lead"),
        ("Bob Martinez", "bob@example.com", "developer"),
        ("Carol Johnson", "carol@example.com", "developer"),
        ("David Kim", "david@example.com", "qa"),
    ]
    cursor.executemany("INSERT OR IGNORE INTO users (name, email, role) VALUES (?, ?, ?)", users)

    projects = [
        ("Copilot Course", "A comprehensive GitHub Copilot training course"),
        ("Task Manager API", "REST API for task management"),
        ("Internal Tools", "Developer productivity tools"),
    ]
    cursor.executemany("INSERT OR IGNORE INTO projects (name, description) VALUES (?, ?)", projects)

    # Generate sample tasks
    now = datetime.now()
    tasks = [
        ("Design course curriculum", "Plan 22 chapters", 1, "completed", 1, 1, now - timedelta(days=30)),
        ("Build slide engine", "HTML/CSS/JS presentation framework", 1, "completed", 1, 1, now - timedelta(days=25)),
        ("Write Chapter 1-5", "Foundation chapters", 2, "completed", 1, 1, now - timedelta(days=20)),
        ("Write Chapter 6-10", "Intermediate chapters", 2, "in_progress", 1, 2, now - timedelta(days=10)),
        ("Write Chapter 11-15", "Advanced chapters", 2, "pending", 1, 2, now + timedelta(days=5)),
        ("Write Chapter 16-22", "Expert chapters", 2, "pending", 1, 3, now + timedelta(days=15)),
        ("Design REST API", "Define endpoints and models", 1, "completed", 2, 2, now - timedelta(days=20)),
        ("Implement CRUD endpoints", "Build core API routes", 1, "in_progress", 2, 2, now - timedelta(days=5)),
        ("Add authentication", "JWT-based auth", 2, "pending", 2, 3, now + timedelta(days=10)),
        ("Write API tests", "Comprehensive test suite", 2, "pending", 2, 4, now + timedelta(days=12)),
        ("Setup CI/CD pipeline", "GitHub Actions workflow", 3, "pending", 3, 1, now + timedelta(days=20)),
        ("Code review automation", "PR review bot", 4, "pending", 3, 3, now + timedelta(days=25)),
    ]

    cursor.executemany(
        """INSERT OR IGNORE INTO tasks 
           (title, description, priority, status, project_id, assignee_id, due_date) 
           VALUES (?, ?, ?, ?, ?, ?, ?)""",
        tasks
    )

    conn.commit()
    conn.close()
    print(f"Database created at: {Path(db_path).absolute()}")
    print(f"  Users: {len(users)}")
    print(f"  Projects: {len(projects)}")
    print(f"  Tasks: {len(tasks)}")


def query_summary(db_path: str = "tasks.db") -> None:
    """Query the database to show a summary (what MCP enables)."""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    print("\n═══ Task Summary ═══")
    cursor.execute("""
        SELECT status, COUNT(*) as count 
        FROM tasks 
        GROUP BY status 
        ORDER BY count DESC
    """)
    for row in cursor.fetchall():
        print(f"  {row['status']:<15} {row['count']}")

    print("\n═══ High Priority Pending ═══")
    cursor.execute("""
        SELECT t.title, u.name as assignee, t.due_date
        FROM tasks t 
        JOIN users u ON t.assignee_id = u.id
        WHERE t.priority <= 2 AND t.status = 'pending'
        ORDER BY t.priority, t.due_date
    """)
    for row in cursor.fetchall():
        print(f"  [{row['assignee']}] {row['title']} (due: {row['due_date'][:10]})")

    conn.close()


if __name__ == "__main__":
    create_database()
    query_summary()
    
    print("\n─────────────────────────────────────")
    print("Database ready! Now try in Agent mode:")
    print('  "Query the tasks database and show me a project status report"')
    print("  The agent will use MCP to access this database directly.")
