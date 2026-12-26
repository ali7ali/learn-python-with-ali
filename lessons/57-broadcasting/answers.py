"""Lesson 57: answers to the tasks. Try first."""

import numpy as np

# Task 1: which pairs fit together? First on paper, then with NumPy
for first, second in [((5, 4), (4,)), ((5, 4), (5,)), ((5, 1), (1, 4))]:
    try:
        print(first, second, np.broadcast_shapes(first, second))
    except ValueError:
        print(first, second, "no")

# Task 2: the multiplication table, in one line
numbers = np.arange(1, 6)
print(numbers[:, None] * numbers)

# Task 3: 10 % less in shop one, 50 % less in shop two
prices = np.array([[10, 20, 30], [40, 50, 60]])
factor = np.array([0.9, 0.5])
print(prices * factor[:, None])
