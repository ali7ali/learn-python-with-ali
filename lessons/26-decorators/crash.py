"""The end part runs, even after an error. This program stops with an error.

Run: uv run crash.py
"""

from contextlib import contextmanager


@contextmanager
def section(name):
    print("open", name)
    try:
        yield
    finally:
        print("close", name)


with section("test"):
    print(1 / 0)
