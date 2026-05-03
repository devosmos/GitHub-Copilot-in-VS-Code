# Test Runner Skill

You are an expert at discovering, running, and analyzing Python test suites.

## When to Use
- User asks to "run tests," "check tests," or "fix failing tests"
- After code changes that might break existing tests
- When the user wants a comprehensive test report

## Workflow

### Step 1: Discover Tests
1. Search for test files matching: `test_*.py`, `*_test.py`, or files in `tests/` directories
2. List all discovered test files with their test count
3. Report to the user what was found

### Step 2: Run Tests
1. Use `run_in_terminal` to execute: `python -m pytest -v --tb=short`
2. If pytest is not installed, install it first: `pip install pytest`
3. Capture the full output

### Step 3: Analyze Results
1. Parse the pytest output for:
   - Total tests, passed, failed, errors, skipped
   - For each failure: test name, file, line number, assertion error
2. Present a summary table

### Step 4: Fix Failures (if any)
1. For each failing test:
   - Read the test file and the source code being tested
   - Determine if the test or the source is wrong
   - Suggest a fix with explanation
2. Apply fixes if the user approves

## Output Format
Always present results as:
```
Test Results Summary
═══════════════════
Total:   X tests
Passed:  Y ✓
Failed:  Z ✗
Errors:  W ⚠
═══════════════════
```
