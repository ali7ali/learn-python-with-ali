"""The same sum in three ways. Run: uv run three_sums.py"""

from timeit import timeit

import numpy as np

N = 10_000_000
numbers = list(range(N))
array = np.arange(N)


def loop():
    result = 0
    for number in numbers:
        result += number
    return result


assert loop() == sum(numbers) == array.sum()

for name, function, repeat in [
    ("loop", loop, 3),
    ("sum", lambda: sum(numbers), 3),
    ("NumPy", lambda: array.sum(), 20),
]:
    seconds = timeit(function, number=repeat) / repeat
    print(f"{name:<6} {seconds * 1000:7.1f} ms")
