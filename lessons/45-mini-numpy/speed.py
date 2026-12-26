"""Lesson 45: how fast is the real NumPy? Run: uv run speed.py"""

import random
from time import perf_counter

import numpy as np
from mininp import Array

SIZE = 200
dice = random.Random(1)
values = [[dice.random() for _ in range(SIZE)] for _ in range(SIZE)]

mine = Array(values)
start = perf_counter()
result = mine @ mine
my_time = perf_counter() - start

real = np.array(values)
real @ real  # the first call also loads the library
start = perf_counter()
for _ in range(100):
    real_result = real @ real
real_time = (perf_counter() - start) / 100

print("same result:", np.allclose(result.tolist(), real_result))
print(f"mine:  {my_time * 1000:.0f} ms")
print(f"NumPy: {real_time * 1000:.2f} ms")
print(f"{my_time / real_time:.0f} times faster")
