"""Lesson 56: answers to the tasks. Try first."""

import numpy as np

table = np.arange(20).reshape(4, 5)

# Task 1: the last column, and every second row
print(table[:, -1])
print(table[::2])

# Task 2: cut the border off
print(table[1:-1, 1:-1])


# Task 3: the function must not change the original
def without_negative(numbers):
    result = numbers.copy()
    result[result < 0] = 0
    return result


original = np.array([3, -1, 4, -5])
print(without_negative(original), original)
