# ============================================================
# Chapter 03: Inline Suggestions — Build a Calculator
# ============================================================
# INSTRUCTIONS:
# 1. Open this file in VS Code with Copilot active
# 2. Place your cursor inside each method
# 3. Type the start of the implementation or just wait
# 4. Press Tab to accept, Ctrl+Right for word-by-word
# 5. Try dismissing with Esc and triggering with Alt+\
# ============================================================


class Calculator:
    """A simple calculator that demonstrates Copilot inline suggestions."""

    def __init__(self):
        self.history: list[str] = []

    def add(self, a: float, b: float) -> float:
        """Add two numbers and record the operation."""
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result

    def subtract(self, a: float, b: float) -> float:
        """Subtract b from a and record the operation."""
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        return result

    # TIP: Place cursor below and type 'def multiply'
    # Let Copilot suggest the full method!
    def multiply(self, a: float, b: float) -> float:
        """Multiply two numbers and record the operation."""
        result = a * b
        self.history.append(f"{a} * {b} = {result}")
        return result

    # Now try writing a comment and letting Copilot implement:
    # Divide a by b, handle division by zero, record the operation
    def divide(self, a: float, b: float) -> float:
        """Divide a by b with zero-division handling."""
        if b == 0:
            raise ValueError("Cannot divide by zero")
        result = a / b
        self.history.append(f"{a} / {b} = {result}")
        return result

    def get_history(self) -> list[str]:
        """Return the history of all operations."""
        return self.history.copy()

    # CHALLENGE: Add a 'power' method using only a comment
    # Write a comment below describing a power/exponent method,
    # then let Copilot generate the implementation:
    #
    # Calculate a raised to the power of b and record the operation


# Try the calculator
if __name__ == "__main__":
    calc = Calculator()
    
    print(calc.add(10, 5))        # 15.0
    print(calc.subtract(10, 3))   # 7.0
    print(calc.multiply(4, 7))    # 28.0
    print(calc.divide(20, 4))     # 5.0
    
    print("\nOperation History:")
    for entry in calc.get_history():
        print(f"  {entry}")
