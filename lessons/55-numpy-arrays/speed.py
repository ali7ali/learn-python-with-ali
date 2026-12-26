"""One million temperatures: list or array? Run: uv run speed.py"""

from timeit import timeit

import numpy as np

N = 1_000_000
array = np.linspace(-10, 45, N)
numbers = array.tolist()


def with_list():
    return [c * 1.8 + 32 for c in numbers]


def with_numpy():
    return array * 1.8 + 32


assert np.allclose(with_list(), with_numpy())

slow = min(timeit(with_list, number=1) for _ in range(10))
fast = min(timeit(with_numpy, number=1) for _ in range(50))
print(f"list:  {slow * 1000:6.1f} ms")
print(f"NumPy: {fast * 1000:6.1f} ms")
print(f"{slow / fast:.0f} times faster")
