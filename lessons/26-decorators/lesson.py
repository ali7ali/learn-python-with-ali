"""Lesson 26: decorators and context managers. Run: uv run lesson.py"""

from contextlib import contextmanager
from functools import cache, wraps


# Step 1: a function that wraps a function
def loud(function):
    def wrapper():
        print("start")
        function()
        print("end")

    return wrapper


def train():
    print("training")


train = loud(train)
train()


# Step 2: the same thing with @
@loud
def test():
    print("testing")


test()


# Step 3: any arguments, and the result
def log(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        result = function(*args, **kwargs)
        print(function.__name__, args, kwargs, "->", result)
        return result

    return wrapper


@log
def layer(x, weight=2):
    return x * weight


layer(5)
layer(5, weight=3)
print(layer.__name__)


# Step 4 and 5: before and after, with a context manager
@contextmanager
def section(name):
    print("open", name)
    try:
        yield
    finally:
        print("close", name)


with section("data"):
    print("working")


# Step 6: a decorator from Python that remembers results
@cache
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)


print(fib(30), fib.cache_info().misses)
