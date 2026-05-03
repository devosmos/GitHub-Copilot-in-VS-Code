# ============================================================
# Chapter 18: Hooks — Lifecycle Automation Demo
# ============================================================
# EXERCISE:
# 1. Review the .vscode/settings.json in this folder for hook config
# 2. Open this file in Agent mode
# 3. Ask the agent to modify the code (e.g., "add error handling")
# 4. Observe how hooks auto-trigger after edits:
#    - Black formatter runs on save
#    - Secret detection hook checks for hardcoded credentials
#
# DEMO: The hooks in .vscode/settings.json will:
# - Auto-format Python files after agent edits (Black)
# - Block files that contain hardcoded secrets
# - Block dangerous terminal commands (rm -rf /)
# ============================================================

import logging
from datetime import datetime
from typing import Optional


# Configure logging (hooks would log to this file)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.StreamHandler(),
    ],
)
logger = logging.getLogger("hooks-demo")


class AuditLog:
    """Tracks all actions for compliance — hooks feed into this."""

    def __init__(self):
        self.entries: list[dict] = []

    def record(self, action: str, details: str, user: str = "copilot-agent") -> None:
        """Record an action in the audit log.

        Args:
            action: The type of action (e.g., 'file_edit', 'command_run').
            details: Description of what happened.
            user: Who performed the action.
        """
        entry = {
            "timestamp": datetime.now().isoformat(),
            "action": action,
            "details": details,
            "user": user,
        }
        self.entries.append(entry)
        logger.info("AUDIT: %s — %s — %s", action, user, details)

    def get_entries(
        self,
        action_filter: Optional[str] = None,
        since: Optional[datetime] = None,
    ) -> list[dict]:
        """Retrieve audit log entries with optional filters.

        Args:
            action_filter: Only return entries matching this action type.
            since: Only return entries after this timestamp.

        Returns:
            Filtered list of audit log entries.
        """
        results = self.entries
        if action_filter:
            results = [e for e in results if e["action"] == action_filter]
        if since:
            results = [
                e
                for e in results
                if datetime.fromisoformat(e["timestamp"]) > since
            ]
        return results

    def summary(self) -> dict[str, int]:
        """Get a summary count of actions by type.

        Returns:
            Dictionary mapping action types to their counts.
        """
        counts: dict[str, int] = {}
        for entry in self.entries:
            action = entry["action"]
            counts[action] = counts.get(action, 0) + 1
        return counts


# ── Demo: Security validation hook logic ──────────────────

def check_for_secrets(file_content: str) -> list[str]:
    """Check if file content contains potential secrets.

    This is the kind of check a hook would perform.

    Args:
        file_content: The content of the file to check.

    Returns:
        List of detected secret patterns.
    """
    secret_patterns = [
        "API_KEY",
        "SECRET_KEY",
        "PASSWORD",
        "PRIVATE_KEY",
        "ACCESS_TOKEN",
        "aws_secret",
        "ssh-rsa",
    ]
    found = []
    for pattern in secret_patterns:
        if pattern.lower() in file_content.lower():
            found.append(pattern)
    return found


def check_dangerous_command(command: str) -> bool:
    """Check if a terminal command is dangerous.

    Args:
        command: The command to evaluate.

    Returns:
        True if the command is considered dangerous.
    """
    dangerous = [
        "rm -rf /",
        "rm -rf ~",
        "format c:",
        ":(){:|:&};:",
        "dd if=/dev/zero",
        "mkfs.",
        "> /dev/sda",
    ]
    return any(d in command.lower() for d in dangerous)


if __name__ == "__main__":
    audit = AuditLog()

    # Simulate hook-recorded events
    audit.record("file_edit", "Modified example_hooks.py")
    audit.record("format_run", "Black formatter applied to example_hooks.py")
    audit.record("secret_check", "No secrets detected in example_hooks.py")
    audit.record("command_run", "python -m pytest tests/")
    audit.record("command_blocked", "Blocked: rm -rf / — dangerous command")

    print("=== Audit Log Summary ===")
    for action, count in audit.summary().items():
        print(f"  {action}: {count}")

    print("\n=== Security Checks ===")
    safe_code = 'x = 42\nprint("Hello")'
    unsafe_code = 'API_KEY = "sk-1234"\npassword = "secret123"'

    print(f"  Safe code secrets: {check_for_secrets(safe_code)}")
    print(f"  Unsafe code secrets: {check_for_secrets(unsafe_code)}")

    print(f"\n  'ls -la' dangerous? {check_dangerous_command('ls -la')}")
    print(f"  'rm -rf /' dangerous? {check_dangerous_command('rm -rf /')}")
