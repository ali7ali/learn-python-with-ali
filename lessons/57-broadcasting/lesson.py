"""Lesson 57: broadcasting. Run: uv run lesson.py"""

import numpy as np

# 2 shops, 3 products
prices = np.array([[10, 20, 30], [40, 50, 60]])

# Step 1: one number for all
print(prices + 1)

# Step 2: one row for all the rows
extra = np.array([1, 2, 3])
print(prices.shape, extra.shape)
print(prices + extra)

# Step 3: the rule. Both sizes are equal, or one of them is 1
print(np.broadcast_shapes((2, 3), (3,)))
print(np.broadcast_shapes((4, 1, 3), (2, 1)))
try:
    prices + np.array([100, 200])
except ValueError as error:
    print(error)

# Step 4: one number for each row
per_shop = np.array([100, 200])
print(per_shop[:, None].shape)
print(prices + per_shop[:, None])

# Step 5: everybody with everybody
places = np.array([0, 3, 10])
print(places[:, None] - places)
print(np.abs(places[:, None] - places))

# Step 6: the silent bug
right = np.array([1.0, 2.0, 3.0])
guess = np.array([[1.0], [2.0], [3.0]])
print((guess - right).shape)
print(((guess - right) ** 2).mean())
print(((guess[:, 0] - right) ** 2).mean())
