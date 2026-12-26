"""Lesson 25: answers to the tasks. Try first."""

from itertools import islice


# Task 1: squares, one after the other
def squares(n):
    """Give back 1, 4, 9 and so on, n numbers in total."""
    for number in range(1, n + 1):
        yield number**2


print(list(squares(4)))


# Task 2: an endless training set
def repeat(items):
    """Go through the items again and again."""
    while True:
        yield from items


print(list(islice(repeat(["cat", "dog", "bird"]), 7)))


# Task 3: windows of tokens
def windows(tokens, size):
    """Give back all parts of the list with this size."""
    for start in range(len(tokens) - size + 1):
        yield tokens[start : start + size]


print(list(windows(["the", "cat", "sat", "down"], 2)))
