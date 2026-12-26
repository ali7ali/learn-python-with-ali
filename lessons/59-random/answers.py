"""Lesson 59: answers to the tasks. Try first."""

import numpy as np

rng = np.random.default_rng(7)

# Task 1: two dice. How likely is the sum 7?
dice = rng.integers(1, 7, size=(1_000_000, 2))
print((dice.sum(axis=1) == 7).mean().round(3), round(6 / 36, 3))

# Task 2: 80 % for training, 20 % for the test, and nothing in both
order = rng.permutation(10)
train, test = order[:8], order[8:]
print(len(train), len(test), np.intersect1d(train, test))

# Task 3: the area of a circle gives us pi
points = rng.random((1_000_000, 2))
inside = (points**2).sum(axis=1) < 1
print((4 * inside.mean()).round(2))
