# ============================================================
# Chapter 12: Agent Skills — Sample Test Suite
# ============================================================
# This file provides sample code and tests to demonstrate
# how the test-runner skill works.
#
# EXERCISE:
# 1. Review the sample-skill/ folder (instructions.md, run_tests.sh)
# 2. In Agent mode, ask Copilot to run the tests
# 3. Watch how the agent follows the skill instructions:
#    - Discovers test files
#    - Runs pytest
#    - Analyzes results
#    - Suggests fixes for failures
# ============================================================


def fibonacci(n: int) -> int:
    """Calculate the nth Fibonacci number.
    
    Args:
        n: The position in the Fibonacci sequence (0-indexed).
        
    Returns:
        The nth Fibonacci number.
        
    Raises:
        ValueError: If n is negative.
    """
    if n < 0:
        raise ValueError(f"n must be non-negative, got {n}")
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def is_palindrome(text: str) -> bool:
    """Check if a string is a palindrome (case-insensitive, ignoring spaces).
    
    Args:
        text: The string to check.
        
    Returns:
        True if the text is a palindrome.
    """
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def flatten_list(nested: list) -> list:
    """Flatten a nested list into a single list.
    
    Args:
        nested: A potentially nested list.
        
    Returns:
        A flat list containing all elements.
    """
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)
    return result


# ── Tests (for the skill to discover and run) ──────────────

def test_fibonacci_base_cases():
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1


def test_fibonacci_sequence():
    assert fibonacci(5) == 5
    assert fibonacci(10) == 55
    assert fibonacci(20) == 6765


def test_fibonacci_negative():
    import pytest
    with pytest.raises(ValueError):
        fibonacci(-1)


def test_is_palindrome_true():
    assert is_palindrome("racecar") == True
    assert is_palindrome("A man a plan a canal Panama") == True


def test_is_palindrome_false():
    assert is_palindrome("hello") == False
    assert is_palindrome("python") == False


def test_flatten_simple():
    assert flatten_list([1, [2, 3], [4, [5, 6]]]) == [1, 2, 3, 4, 5, 6]


def test_flatten_empty():
    assert flatten_list([]) == []
    assert flatten_list([[], [[]]]) == []


if __name__ == "__main__":
    # Quick manual test
    print(f"fibonacci(10) = {fibonacci(10)}")
    print(f"is_palindrome('racecar') = {is_palindrome('racecar')}")
    print(f"flatten([1,[2,[3]]]) = {flatten_list([1, [2, [3]]])}")
