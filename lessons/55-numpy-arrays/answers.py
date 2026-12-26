"""Lesson 55: answers to the tasks. Try first."""

import numpy as np

# Task 1: from kilometers to miles
km = np.array([5, 10, 21.1, 42.2])
print(np.round(km * 0.6214, 1))

# Task 2: a chessboard with 0 and 1
rows = np.arange(8)
board = np.array([(rows + row) % 2 for row in range(8)])
print(board.shape, board.sum())
print(board[:2])

# Task 3: a picture has numbers from 0 to 255. Make them numbers from 0 to 1.
picture = np.array([[0, 51], [102, 255]], dtype=np.uint8)
scaled = picture.astype(np.float32) / 255
print(scaled, scaled.dtype)
