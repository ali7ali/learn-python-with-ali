"""Lesson 01: the same sum, two ways. Run: uv run --with numpy speed.py"""

import time

import numpy as np

numbers = list(range(10_000_000))
array = np.arange(10_000_000)

start = time.perf_counter()
total = 0
for number in numbers:
    total = total + number
loop_time = time.perf_counter() - start

start = time.perf_counter()
fast_total = array.sum()
numpy_time = time.perf_counter() - start

print("Same result:", total == fast_total)
print(f"Loop:  {loop_time:.3f} seconds")
print(f"NumPy: {numpy_time:.3f} seconds")
