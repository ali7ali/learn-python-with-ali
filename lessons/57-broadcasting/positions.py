"""A language model adds a position to every word. Run: uv run positions.py"""

import numpy as np

words = np.zeros((32, 10, 64))  # 32 texts, 10 words, 64 numbers for each word
positions = np.zeros((10, 64))  # one row for each place in the text
bias = np.zeros(64)

print((words + positions).shape)
print((words + positions + bias).shape)

lengths = np.array([3, 1, 4])  # three texts with different lengths
mask = np.arange(5) < lengths[:, None]
print(mask.astype(int))
