# ============================================================
# Chapter 04: Next Edit Suggestions — Rename Propagation
# ============================================================
# INSTRUCTIONS:
# 1. Open this file in VS Code with Copilot active
# 2. Rename 'username' to 'user_name' in the first function
# 3. Watch the gutter arrows appear suggesting the same
#    rename in all other locations
# 4. Press Tab to jump to each suggestion and accept
# ============================================================


def get_user_profile(username: str) -> dict:
    """Fetch a user profile by username."""
    # NES EXERCISE: Rename 'username' to 'user_name' here
    # Then watch Copilot suggest renaming it everywhere else
    profile = {
        "username": username,
        "display_name": username.title(),
        "email": f"{username}@example.com",
    }
    return profile


def validate_username(username: str) -> bool:
    """Check if a username meets the requirements."""
    if len(username) < 3:
        print(f"Username '{username}' is too short")
        return False
    if not username.isalnum():
        print(f"Username '{username}' contains invalid characters")
        return False
    return True


def format_greeting(username: str) -> str:
    """Create a personalized greeting."""
    return f"Welcome back, {username}!"


# EXERCISE 2: Change the return type of get_user_profile
# from dict to a proper dataclass, and watch NES suggest
# updates to all the functions that use it.

if __name__ == "__main__":
    user = "copilotfan"
    if validate_username(user):
        profile = get_user_profile(user)
        print(format_greeting(user))
        print(f"Profile: {profile}")
