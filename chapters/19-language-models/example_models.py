# ============================================================
# Chapter 19: Language Models — Multi-Model Demo
# ============================================================
# EXERCISE:
# Try each section below with different models to see how
# they perform. Switch models in the Chat panel model picker.
#
# Task 1 (Quick — try GPT-4o-mini): "Add type hints to all functions"
# Task 2 (Nuanced — try Claude): "Refactor to use the Strategy pattern"
# Task 3 (Reasoning — try o1): "Optimize the algorithm complexity"
# ============================================================


# ── Task 1: Type Hints (Great for quick models) ──────────

def calculate_statistics(numbers):
    """Calculate mean, median, and standard deviation."""
    n = len(numbers)
    mean = sum(numbers) / n
    
    sorted_nums = sorted(numbers)
    mid = n // 2
    median = sorted_nums[mid] if n % 2 else (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
    
    variance = sum((x - mean) ** 2 for x in numbers) / n
    std_dev = variance ** 0.5
    
    return {"mean": mean, "median": median, "std_dev": std_dev}


def filter_and_transform(data, min_val, max_val, transform):
    """Filter data to a range and apply a transformation."""
    filtered = [x for x in data if min_val <= x <= max_val]
    return [transform(x) for x in filtered]


# ── Task 2: Strategy Pattern (Great for reasoning models) ─

class TaskSorter:
    """Sorts tasks — ask Claude to refactor to Strategy pattern.
    
    Currently uses if/elif to choose sort method.
    A better design: separate strategy classes for each sort.
    """

    def sort_tasks(self, tasks, method="priority"):
        if method == "priority":
            return sorted(tasks, key=lambda t: t.get("priority", 99))
        elif method == "due_date":
            return sorted(tasks, key=lambda t: t.get("due_date", "9999"))
        elif method == "title":
            return sorted(tasks, key=lambda t: t.get("title", "").lower())
        elif method == "status":
            order = {"in_progress": 0, "pending": 1, "completed": 2}
            return sorted(tasks, key=lambda t: order.get(t.get("status", ""), 3))
        else:
            return tasks


# ── Task 3: Algorithm Optimization (Great for o1) ────────

def find_pairs_with_sum(numbers, target):
    """Find all unique pairs that sum to target.

    Current: O(n²) brute force — ask o1 to optimize to O(n).
    """
    pairs = []
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] + numbers[j] == target:
                pair = tuple(sorted([numbers[i], numbers[j]]))
                if pair not in pairs:
                    pairs.append(pair)
    return pairs


def longest_increasing_subsequence(sequence):
    """Find the length of the longest increasing subsequence.

    Current: O(2^n) recursive — ask o1 to optimize with DP to O(n log n).
    """
    if not sequence:
        return 0
    
    def helper(index, prev):
        if index == len(sequence):
            return 0
        skip = helper(index + 1, prev)
        take = 0
        if sequence[index] > prev:
            take = 1 + helper(index + 1, sequence[index])
        return max(skip, take)
    
    return helper(0, float("-inf"))


if __name__ == "__main__":
    # Task 1: Statistics
    stats = calculate_statistics([4, 8, 15, 16, 23, 42])
    print(f"Statistics: {stats}")

    # Task 2: Sorting
    tasks = [
        {"title": "Design API", "priority": 1, "status": "completed"},
        {"title": "Write tests", "priority": 2, "status": "pending"},
        {"title": "Deploy app", "priority": 3, "status": "in_progress"},
        {"title": "Code review", "priority": 1, "status": "pending"},
    ]
    sorter = TaskSorter()
    for method in ["priority", "title", "status"]:
        result = sorter.sort_tasks(tasks, method)
        names = [t["title"] for t in result]
        print(f"Sort by {method}: {names}")

    # Task 3: Pairs
    nums = [2, 7, 11, 15, 3, 6, 8, 1]
    print(f"Pairs summing to 9: {find_pairs_with_sum(nums, 9)}")
    
    # Task 3: LIS
    seq = [10, 9, 2, 5, 3, 7, 101, 18]
    print(f"LIS length: {longest_increasing_subsequence(seq)}")
