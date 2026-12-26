"""Lesson 02: shows the folder where the program runs. Run: uv run where.py"""

from pathlib import Path

print("I run in:", Path.cwd().name)
