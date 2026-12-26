"""How much memory does a model need? Run: uv run model_size.py"""

import numpy as np

print(np.zeros(1000, dtype=np.float64).nbytes)
print(np.zeros(1000, dtype=np.float32).nbytes)
print(np.zeros(1000, dtype=np.float16).nbytes)

parameters = 7_000_000_000
for dtype in [np.float32, np.float16]:
    size = parameters * np.dtype(dtype).itemsize / 1e9
    print(np.dtype(dtype), size, "GB")

# A small picture: 28 rows, 28 columns, numbers from 0 to 255
picture = np.zeros((28, 28), dtype=np.uint8)
picture[10:18, 6:22] = 255
batch = np.stack([picture] * 32)
print(picture.shape, batch.shape, batch.dtype)
