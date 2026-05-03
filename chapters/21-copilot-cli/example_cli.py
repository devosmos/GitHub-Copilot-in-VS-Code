# ============================================================
# Chapter 21: Copilot in the Terminal
# ============================================================
# EXERCISE:
# Practice using Copilot in the terminal.
#
# Step 1: Run this script in the VS Code terminal
# Step 2: Use terminal inline chat (Ctrl+I) to try:
#   - "find all .py files in this project"
#   - "count lines of code in all Python files"
#   - "show git status in short format"
#
# Step 3: Use @terminal in Chat:
#   - If a command fails, ask "@terminal explain the error"
#   - Ask "@terminal how do I run this script with arguments"
#
# Step 4: Try gh copilot (if installed):
#   - gh copilot suggest "find files larger than 1MB"
#   - gh copilot explain "find . -name '*.py' | xargs wc -l"
# ============================================================

import argparse
import os
import sys
from pathlib import Path


def find_python_files(root_dir: str = ".") -> list[Path]:
    """Recursively find all Python files in a directory.
    
    Try: Ask terminal chat to generate the shell equivalent.
    """
    root = Path(root_dir)
    py_files = sorted(root.rglob("*.py"))
    return [f for f in py_files if ".venv" not in str(f) and "node_modules" not in str(f)]


def count_lines(filepath: Path) -> dict:
    """Count lines of code, comments, and blanks in a file.
    
    Try: Ask terminal chat for a one-liner that does this.
    """
    code_lines = 0
    comment_lines = 0
    blank_lines = 0
    
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            for line in f:
                stripped = line.strip()
                if not stripped:
                    blank_lines += 1
                elif stripped.startswith("#"):
                    comment_lines += 1
                else:
                    code_lines += 1
    except (UnicodeDecodeError, PermissionError) as e:
        print(f"  Warning: Could not read {filepath}: {e}", file=sys.stderr)
        
    return {
        "code": code_lines,
        "comments": comment_lines,
        "blanks": blank_lines,
        "total": code_lines + comment_lines + blank_lines,
    }


def project_summary(root_dir: str = ".") -> None:
    """Print a summary of Python files in the project.
    
    Try generating this same report with terminal commands:
    - "count lines in all Python files and show a summary"
    """
    files = find_python_files(root_dir)
    
    if not files:
        print(f"No Python files found in {root_dir}")
        return

    total_stats = {"files": 0, "code": 0, "comments": 0, "blanks": 0, "total": 0}
    
    print(f"\n{'File':<50} {'Code':>6} {'Comment':>8} {'Blank':>6} {'Total':>6}")
    print("─" * 78)
    
    for filepath in files:
        stats = count_lines(filepath)
        rel_path = str(filepath.relative_to(root_dir))
        if len(rel_path) > 48:
            rel_path = "..." + rel_path[-45:]
        
        print(f"{rel_path:<50} {stats['code']:>6} {stats['comments']:>8} {stats['blanks']:>6} {stats['total']:>6}")
        
        total_stats["files"] += 1
        for key in ["code", "comments", "blanks", "total"]:
            total_stats[key] += stats[key]

    print("─" * 78)
    print(f"{'TOTAL (' + str(total_stats['files']) + ' files)':<50} {total_stats['code']:>6} {total_stats['comments']:>8} {total_stats['blanks']:>6} {total_stats['total']:>6}")
    
    if total_stats["total"] > 0:
        code_pct = total_stats["code"] / total_stats["total"] * 100
        comment_pct = total_stats["comments"] / total_stats["total"] * 100
        print(f"\n  Code: {code_pct:.1f}%  |  Comments: {comment_pct:.1f}%")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Python project line counter")
    parser.add_argument("path", nargs="?", default=".", help="Root directory to scan")
    parser.add_argument("--verbose", "-v", action="store_true", help="Show extra details")
    args = parser.parse_args()
    
    root = os.path.abspath(args.path)
    print(f"Scanning: {root}")
    project_summary(root)
