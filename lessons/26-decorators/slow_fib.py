"""The same function without a cache. Run: uv run slow_fib.py"""

calls = {"fib": 0}


def fib(n):
    calls["fib"] += 1
    return n if n < 2 else fib(n - 1) + fib(n - 2)


print(fib(30), calls["fib"])
