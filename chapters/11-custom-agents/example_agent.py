# ============================================================
# Chapter 11: Custom Agents — Intentionally Vulnerable Code
# ============================================================
# ⚠️ WARNING: This code contains INTENTIONAL security issues
# for learning purposes. DO NOT use in production!
#
# EXERCISE:
# 1. Read the security-reviewer.agent.md in this folder
# 2. Open Copilot Chat and select the Security Reviewer agent
# 3. Ask it to audit this file
# 4. Review the findings — it should catch all vulnerabilities
# ============================================================

import pickle
import sqlite3
import subprocess


# VULNERABILITY 1: Hardcoded credentials
DATABASE_URL = "postgresql://admin:SuperSecret123@prod-db.example.com:5432/myapp"
API_KEY = "sk-1234567890abcdef1234567890abcdef"


def get_user(username: str) -> dict | None:
    """Fetch a user from the database.
    
    VULNERABILITY 2: SQL Injection — string concatenation in query
    """
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # BAD: String concatenation makes this vulnerable to SQL injection
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    result = cursor.fetchone()
    conn.close()
    return result


def load_user_session(session_data: bytes) -> dict:
    """Load a user session from serialized data.
    
    VULNERABILITY 3: Insecure deserialization with pickle
    """
    # BAD: pickle.loads on untrusted data can execute arbitrary code
    return pickle.loads(session_data)


def run_system_command(user_command: str) -> str:
    """Run a system command provided by the user.
    
    VULNERABILITY 4: Command injection via shell=True
    """
    # BAD: shell=True with user input allows command injection
    result = subprocess.run(
        user_command, shell=True, capture_output=True, text=True
    )
    return result.stdout


def process_data(data: str) -> any:
    """Process user-provided data expression.
    
    VULNERABILITY 5: Code injection via eval()
    """
    # BAD: eval() on user input can execute arbitrary code
    return eval(data)


def get_error_details(error: Exception) -> dict:
    """Return error details for API response.
    
    VULNERABILITY 6: Information leakage in error messages
    """
    # BAD: Exposes internal details like file paths and stack traces
    import traceback
    return {
        "error": str(error),
        "type": type(error).__name__,
        "traceback": traceback.format_exc(),
        "database_url": DATABASE_URL,  # Never expose connection strings!
    }


if __name__ == "__main__":
    # This demonstrates the vulnerable code
    # The security reviewer agent should flag ALL of these
    print("Hardcoded API key:", API_KEY[:10] + "...")
    print("User lookup:", get_user("alice"))
    print("Eval result:", process_data("2 + 2"))
