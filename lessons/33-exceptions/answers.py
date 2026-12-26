"""Lesson 33: answers to the tasks. Try first."""

import json


# Task 1: a safe average
def average(numbers):
    """Return the average, or None for an empty list."""
    try:
        return sum(numbers) / len(numbers)
    except ZeroDivisionError:
        return None


print(average([1, 2, 6]), average([]))


# Task 2: a clear error
def set_lr(lr):
    """Check a learning rate, and return it."""
    if not 0 < lr <= 1:
        raise ValueError(f"the learning rate must be between 0 and 1, not {lr}")
    return lr


try:
    set_lr(-1)
except ValueError as error:
    print(error)


# Task 3: try again
def retry(function, attempts=3):
    """Call a function again when the connection fails."""
    for attempt in range(1, attempts + 1):
        try:
            return function()
        except ConnectionError as error:
            print(f"attempt {attempt}: {error}")
            if attempt == attempts:
                raise


answers = iter(["", "", '{"text": "hello"}'])


def ask_server():
    """Pretend that the server fails two times."""
    answer = next(answers)
    if not answer:
        raise ConnectionError("no answer")
    return json.loads(answer)["text"]


print(retry(ask_server))
