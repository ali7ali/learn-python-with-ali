"""Lesson 61: answers to the tasks. Try first."""

import numpy as np

# Task 1: guess the strides first
cube = np.zeros((2, 3, 4), dtype=np.float32)
print(cube.strides)

# Task 2: find a number by hand, in the long row of bytes
table = np.arange(12, dtype=np.int64).reshape(3, 4)
row, column = 2, 1
place = row * table.strides[0] + column * table.strides[1]
print(place, np.frombuffer(table.tobytes(), dtype=np.int64)[place // 8], table[2, 1])

# Task 3: broadcasting needs no memory. A step of 0 bytes!
line = np.arange(3, dtype=np.int64)
big = np.broadcast_to(line, (1_000_000, 3))
print(big.shape, big.strides)
