"""Lesson 61: inside an array. Run: uv run lesson.py"""

import numpy as np

# Step 1: one long row of bytes
table = np.arange(6, dtype=np.int64).reshape(2, 3)
print(table)
print(table.itemsize, table.nbytes)

# Step 2: strides. How many bytes to the next row, and to the next column?
print(table.strides)

# Step 3: a new view needs only new strides
print(table.T.strides)
print(np.shares_memory(table, table.T))
print(table[:, ::2].strides)

# Step 4: two orders in memory
rows_first = np.array([[0, 1, 2], [3, 4, 5]], order="C")
columns_first = np.array([[0, 1, 2], [3, 4, 5]], order="F")
print(rows_first.ravel(order="K"), rows_first.strides)
print(columns_first.ravel(order="K"), columns_first.strides)
print((rows_first == columns_first).all())
print(table.flags.c_contiguous, table.T.flags.c_contiguous)
