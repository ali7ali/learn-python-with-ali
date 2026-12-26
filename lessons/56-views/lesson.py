"""Lesson 56: indexing, views and copies. Run: uv run lesson.py"""

import numpy as np

table = np.arange(12).reshape(3, 4)
print(table)

# Step 1: row, column
print(table[1, 2])
print(table[1])
print(table[:, 1])
print(table[1:, :2])

# Step 2: masks
temps = np.array([21, 38, 25, -99, 30])
print(temps > 24)
print(temps[temps > 24])
temps[temps == -99] = 0
print(temps)
print(temps[(temps > 20) & (temps < 30)])

# Step 3: a list of places
print(table[[2, 0]])
print(table[:, [3, 0]])

# Step 4: view or copy?
numbers = np.arange(6)
part = numbers[:3]
part[0] = 99
print(numbers)
print(np.shares_memory(numbers, part))

chosen = numbers[[0, 1]]
chosen[0] = -1
print(numbers)
print(np.shares_memory(numbers, chosen))

safe = numbers[:3].copy()
safe[:] = 0
print(numbers)

# Step 5: a new shape
print(np.arange(6).reshape(2, 3))
print(np.arange(6).reshape(3, -1))
print(table.reshape(-1))

# Step 6: rows become columns
print(table.T)
print(table.T.shape)
