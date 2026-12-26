"""Lesson 17: how long does one search take in a list, and in a set?"""

from timeit import timeit

numbers = list(range(1_000_000))
fast = set(numbers)

slow_time = timeit(lambda: -1 in numbers, number=20) / 20
fast_time = timeit(lambda: -1 in fast, number=100_000) / 100_000

print(f"list: {slow_time * 1000:.2f} milliseconds")
print(f"set:  {fast_time * 1000:.6f} milliseconds")
