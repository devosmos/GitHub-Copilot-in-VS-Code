# ============================================================
# Chapter 13: Built-in Agents — Same Task, Three Modes
# ============================================================
# EXERCISE: Try the same task in all 3 modes
#
# [Ask Mode] — Open Chat, select "Ask" mode:
#   "Explain the Logger class and suggest improvements"
#   → Copilot explains without changing anything
#
# [Edit Mode] — Select "Edit" mode:
#   "Add type hints, proper docstrings, and input validation
#    to all methods in the Logger class"
#   → Copilot shows diffs for you to review
#
# [Agent Mode] — Select "Agent" mode:
#   "Refactor this Logger into a production-ready logging module.
#    Add file rotation, different log levels, JSON formatting,
#    and comprehensive pytest tests. Create separate files as
#    needed."
#   → Copilot creates files, writes tests, runs them
# ============================================================

import os
from datetime import datetime


class Logger:
    """A basic logger — intentionally simple for exercise purposes."""

    def __init__(self, filename):
        self.filename = filename
        self.entries = []

    def log(self, message):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = f"[{timestamp}] {message}"
        self.entries.append(entry)

    def error(self, message):
        self.log(f"ERROR: {message}")

    def warning(self, message):
        self.log(f"WARNING: {message}")

    def save(self):
        with open(self.filename, "a") as f:
            for entry in self.entries:
                f.write(entry + "\n")
        self.entries = []

    def read_logs(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                return f.read()
        return ""

    def clear(self):
        self.entries = []
        if os.path.exists(self.filename):
            os.remove(self.filename)

    def search(self, keyword):
        all_logs = self.read_logs()
        return [line for line in all_logs.split("\n") if keyword in line]


if __name__ == "__main__":
    logger = Logger("app.log")
    
    logger.log("Application started")
    logger.log("Processing user request")
    logger.warning("High memory usage detected")
    logger.error("Failed to connect to database")
    logger.log("Retrying connection...")
    logger.log("Connection established")
    
    logger.save()
    
    print("Log contents:")
    print(logger.read_logs())
    
    print("\nError entries:")
    for line in logger.search("ERROR"):
        if line.strip():
            print(f"  {line}")
    
    # Clean up
    logger.clear()
