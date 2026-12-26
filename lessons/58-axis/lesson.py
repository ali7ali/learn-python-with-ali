"""Lesson 58: axis, sums and statistics. Run: uv run lesson.py"""

import numpy as np

# 2 students (rows), 3 tests (columns)
points = np.array([[80, 90, 70], [60, 50, 100]])

# Step 1: everything
print(points.sum(), points.mean(), points.max())

# Step 2: axis 0 goes away, and the columns stay
print(points.sum(axis=0))

# Step 3: axis 1 goes away, and the rows stay
print(points.sum(axis=1))
print(points.argmax(axis=1))

# Step 4: keep the dimension
total = points.sum(axis=1, keepdims=True)
print(total.shape)
print(np.round(points / total, 2))

# Step 5: the middle, and how far from it
pay = np.array([3, 3, 4, 4, 5, 101])
print(pay.mean(), np.median(pay))
print(np.std([4, 5, 6]).round(2), np.std([0, 5, 10]).round(2))

# Step 6: the same scale for every column
people = np.array([[160, 50_000], [170, 60_000], [180, 100_000]])  # cm, pay in a year
mean = people.mean(axis=0)
std = people.std(axis=0)
scaled = (people - mean) / std
print(np.round(scaled, 2))
print(np.round(scaled.mean(axis=0), 2), np.round(scaled.std(axis=0), 2))
