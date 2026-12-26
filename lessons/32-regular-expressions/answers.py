"""Lesson 32: answers to the tasks. Try first."""

import re


# Task 1: all hashtags
def hashtags(text):
    """Return all words that start with a hash sign."""
    return re.findall(r"#\w+", text)


print(hashtags("Learning #python and #ai in 2027"))


# Task 2: hide phone numbers
def hide_numbers(text):
    """Replace every number with 6 or more digits."""
    return re.sub(r"\+?\d{6,}", "<PHONE>", text)


print(hide_numbers("Call +97100000000 or room 12"))


# Task 3: read a log
def read_log(line):
    """Return the step and the loss, or None."""
    match = re.search(r"step=(\d+) .*loss=(\d+\.\d+)", line)
    if match is None:
        return None
    return int(match[1]), float(match[2])


print(read_log("step=300 lr=0.01 loss=1.25"), read_log("saved the model"))
