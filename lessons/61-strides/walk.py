"""Along the rows or along the columns? Run: uv run walk.py"""

from timeit import timeit

import numpy as np

table = np.ones((10_000, 10_000), dtype=np.float32)  # 400 MB
places = range(0, 10_000, 50)  # 200 rows, or 200 columns


def by_rows():
    return sum(table[i].sum() for i in places)


def by_columns():
    return sum(table[:, i].sum() for i in places)


assert by_rows() == by_columns()

fast = min(timeit(by_rows, number=1) for _ in range(20))
slow = min(timeit(by_columns, number=1) for _ in range(20))
print(f"200 rows:    {fast * 1000:5.1f} ms")
print(f"200 columns: {slow * 1000:5.1f} ms")
print(f"{slow / fast:.0f} times slower")
