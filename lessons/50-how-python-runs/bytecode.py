"""Look at the instructions of a function. They change with each version of Python.

Run: uv run bytecode.py
"""

import dis


def add(a, b):
    return a + b


def total(numbers):
    result = 0
    for number in numbers:
        result += number
    return result


dis.dis(add)
print("-" * 40)
dis.dis(total)
