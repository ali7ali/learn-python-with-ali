"""This program stops with an error. Lesson 22 explains why. Run: uv run problem.py"""

step = 0


def next_step():
    step = step + 1  # noqa: F823
    return step


print(next_step())
