"""Measure the time of any function. Run: uv run timer.py"""

import time
from functools import wraps


def timer(function):
    """Print how long every call takes."""

    @wraps(function)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = function(*args, **kwargs)
        seconds = time.perf_counter() - start
        print(f"{function.__name__}: {seconds:.1f} s")
        return result

    return wrapper


@timer
def load_data():
    time.sleep(0.2)


@timer
def train():
    time.sleep(0.5)


load_data()
train()
