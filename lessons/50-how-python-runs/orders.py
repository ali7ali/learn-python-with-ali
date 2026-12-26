"""Few big orders, or many small ones? Run: uv run orders.py"""

from time import perf_counter

import numpy as np

values = np.ones(1_000_000)

for size in [1, 100, 10_000]:
    start = perf_counter()
    orders = 0
    for i in range(0, len(values), size):
        values[i : i + size] * 2.0  # one order to the fast code
        orders += 1
    milliseconds = (perf_counter() - start) * 1000
    print(f"{orders:>9,} orders: {milliseconds:7.1f} ms")
