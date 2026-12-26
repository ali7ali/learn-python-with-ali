"""Lesson 14: a slice of a list is a copy, a slice of a NumPy array is not."""

import numpy as np

numbers = [1, 2, 3, 4]
part = numbers[:2]
part[0] = 99
print(numbers)

array = np.array([1, 2, 3, 4])
part = array[:2]
part[0] = 99
print(array)
