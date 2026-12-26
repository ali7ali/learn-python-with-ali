"""Lesson 26: answers to the tasks. Try first."""

import time
from contextlib import contextmanager
from functools import wraps


# Task 1: count the calls of a function
def count_calls(function):
    """Print the number of the call, every time."""
    count = 0

    @wraps(function)
    def wrapper(*args, **kwargs):
        nonlocal count
        count += 1
        print(f"{function.__name__}: call {count}")
        return function(*args, **kwargs)

    return wrapper


@count_calls
def predict(x):
    return x * 2


print(predict(3), predict(4))


# Task 2: a timer for with
@contextmanager
def timer(name):
    """Print how long the block takes."""
    start = time.perf_counter()
    try:
        yield
    finally:
        print(f"{name}: {time.perf_counter() - start:.1f} s")


with timer("sleep"):
    time.sleep(0.3)


# Task 3: remember results, a small cache of your own
def remember(function):
    """Calculate every result only once."""
    memory = {}

    @wraps(function)
    def wrapper(x):
        if x not in memory:
            memory[x] = function(x)
        return memory[x]

    return wrapper


@remember
def slow_square(x):
    print("calculating", x)
    return x * x


print(slow_square(4))
print(slow_square(4))
