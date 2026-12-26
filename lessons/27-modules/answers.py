"""Lesson 27: answers to the tasks. Try first. Run: uv run answers.py"""

import random
from datetime import date

from textkit.clean import clean


# Task 1: a new function that uses our package
def same_text(first, second):
    """Tell if two texts are the same after cleaning."""
    return clean(first) == clean(second)


# Task 2: days until the exam
def days_until(day, today):
    """Return the number of days between two dates."""
    return (day - today).days


# Task 3: pick examples, the same ones every time
def pick(items, count, seed=0):
    """Return some random items, but always the same ones for the same seed."""
    return random.Random(seed).sample(items, count)


if __name__ == "__main__":
    print(same_text("The end.", "the end"))
    print(days_until(date(2027, 6, 30), date(2027, 6, 1)))
    print(pick(["a", "b", "c", "d", "e"], 2) == pick(["a", "b", "c", "d", "e"], 2))
