"""This program stops with a RecursionError. Run: uv run forever.py"""


def countdown(n):
    return countdown(n - 1)


countdown(3)
