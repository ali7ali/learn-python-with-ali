"""Cut the data into batches, with the right labels. Run: uv run batches.py"""

import numpy as np

pictures = np.arange(6 * 2 * 2).reshape(6, 2, 2)  # 6 very small pictures
labels = np.array([0, 1, 2, 3, 4, 5])
order = np.array([4, 0, 5, 2, 1, 3])  # a mixed order

for start in range(0, len(order), 2):
    chosen = order[start : start + 2]
    batch = pictures[chosen]
    print(chosen, batch.shape, labels[chosen])

flat = pictures.reshape(len(pictures), -1)
print(flat.shape)
