# ============================================================
# Chapter 07: Context & References — Helper Module
# ============================================================
# This file is referenced by example_context.py.
# It provides validation and utility functions.
# 
# EXERCISE:
# In Chat, reference this file with #file:example_helper.py
# to let Copilot understand your validation functions.
# ============================================================

import re


def validate_email(email: str) -> bool:
    """Validate an email address format."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def validate_priority(priority: int) -> bool:
    """Validate that priority is between 1 and 5."""
    return isinstance(priority, int) and 1 <= priority <= 5


def sanitize_text(text: str) -> str:
    """Sanitize text by stripping whitespace and limiting length."""
    text = text.strip()
    if len(text) > 200:
        text = text[:200]
    # Remove any control characters
    text = re.sub(r'[\x00-\x1f\x7f-\x9f]', '', text)
    return text


def format_date(dt) -> str:
    """Format a datetime object to a readable string."""
    return dt.strftime("%Y-%m-%d %H:%M")


# TODO: Ask Copilot with @workspace to find all files
# that could benefit from these validation functions
