"""Lesson 14: answers to the tasks. Try first."""

import copy

# Task 1: add 4 to one list only
first = [1, 2, 3]
second = first.copy()
second.append(4)
print(first, second)

# Task 2: a grid with two separate rows
grid = []
for row in range(2):
    grid.append([0, 0, 0])
grid[0][0] = 1
print(grid)

# Task 3: save the settings before the experiment
layers = [[64, 32], [10]]
backup = copy.deepcopy(layers)
layers[0].append(16)
print(backup)

# Optional 4: += changes a list, but it makes a new number
a = [1]
b = a
a += [2]
print(b, a is b)
a = 1
b = a
a += 2
print(b, a is b)
