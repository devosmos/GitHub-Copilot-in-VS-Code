#!/bin/bash
# ============================================================
# Test Runner Skill — Helper Script
# Discovers and runs Python tests with detailed output
# ============================================================

echo "═══════════════════════════════════════"
echo "  Test Runner Skill — Discovering Tests"
echo "═══════════════════════════════════════"

# Find test files
TEST_FILES=$(find . -name "test_*.py" -o -name "*_test.py" | sort)

if [ -z "$TEST_FILES" ]; then
    echo "⚠ No test files found!"
    echo "  Looking for: test_*.py or *_test.py"
    exit 1
fi

echo "Found test files:"
echo "$TEST_FILES" | while read -r f; do
    count=$(grep -c "def test_" "$f" 2>/dev/null || echo "0")
    echo "  📄 $f ($count tests)"
done

echo ""
echo "═══════════════════════════════════════"
echo "  Running pytest..."
echo "═══════════════════════════════════════"

# Run pytest with verbose output
python -m pytest -v --tb=short 2>&1

EXIT_CODE=$?

echo ""
echo "═══════════════════════════════════════"
echo "  Exit code: $EXIT_CODE"
echo "═══════════════════════════════════════"

exit $EXIT_CODE
