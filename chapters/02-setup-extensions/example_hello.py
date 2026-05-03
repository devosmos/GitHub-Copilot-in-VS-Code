# ============================================================
# Chapter 02: Your First Copilot Experience
# ============================================================
# INSTRUCTIONS:
# 1. Open this file in VS Code with GitHub Copilot active
# 2. Place your cursor at the end of each comment below
# 3. Watch Copilot suggest completions — press Tab to accept
# ============================================================

# Write a function that greets the user by name
def greet(name: str) -> str:
    """Return a greeting message for the given name."""
    return f"Hello, {name}! Welcome to GitHub Copilot."


# Write a function that calculates the area of a circle
# TIP: Start typing 'def' and let Copilot complete it
def area_of_circle(radius: float) -> float:
    """Calculate the area of a circle given its radius."""
    import math
    return math.pi * radius ** 2


# Try it out — run this file with: python example_hello.py
if __name__ == "__main__":
    print(greet("Developer"))
    print(f"Area of circle with radius 5: {area_of_circle(5):.2f}")
    
    # Now try adding your own function below!
    # Type a comment describing what you want, then let Copilot suggest:
    # 
    # Write a function that converts Celsius to Fahrenheit
