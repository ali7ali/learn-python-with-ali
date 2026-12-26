"""Training data that is larger than the memory. Run: uv run tokens.py"""

import tracemalloc
from pathlib import Path

import numpy as np

OUT = Path(__file__).parent / "out"
OUT.mkdir(exist_ok=True)
path = OUT / "tokens.bin"

# Write 50 million token numbers. Two bytes are enough for each one
tokens = np.arange(50_000_000) % 50_000
tokens.astype(np.uint16).tofile(path)
del tokens
print(path.stat().st_size / 1e6, "MB on the disk")

# Open the file, but don't read it
tracemalloc.start()
data = np.memmap(path, dtype=np.uint16, mode="r")
print(data.shape, data[123_456])

# One batch for the training: 4 pieces with 8 tokens
rng = np.random.default_rng(0)
starts = rng.integers(0, len(data) - 8, size=4)
batch = np.stack([data[start : start + 8] for start in starts])
print(batch.shape)
print(batch[0])
print(tracemalloc.get_traced_memory()[1] < 10_000_000)

del data  # close the file, so that Windows can delete it
path.unlink()
