"""Lesson 58: answers to the tasks. Try first."""

import numpy as np

points = np.array([[80, 90, 70], [60, 50, 100], [75, 85, 95]])

# Task 1: the best student, and the hardest test
print(points.mean(axis=1).argmax(), points.mean(axis=0).argmin())

# Task 2: how far is every student from the mean of the test?
print(points - points.mean(axis=0))

# Task 3: 10 pictures with 4 x 4 pixels and 3 colors. One mean for each color
pictures = np.ones((10, 4, 4, 3)) * np.array([1, 2, 3])
print(pictures.mean(axis=(0, 1, 2)))
