"""Lesson 60: answers to the tasks. Try first."""

import numpy as np

# Task 1: which products work? (first shape, second shape)
for first, second in [((2, 3), (3, 5)), ((2, 3), (2, 3)), ((8, 2, 3), (3, 4))]:
    try:
        print(first, second, (np.ones(first) @ np.ones(second)).shape)
    except ValueError:
        print(first, second, "no")

# Task 2: how alike are the words? Rows with length 1, and then every pair
words = np.array([[3.0, 4.0], [6.0, 8.0], [-4.0, 3.0]])
length = np.sqrt((words**2).sum(axis=1, keepdims=True))
unit = words / length
print(np.round(unit @ unit.T, 2))

# Task 3: the same with einsum
print(np.round(np.einsum("ad,bd->ab", unit, unit), 2))
