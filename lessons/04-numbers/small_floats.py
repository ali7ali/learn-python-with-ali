"""Lesson 04: the same number with fewer bits. Run: uv run --with numpy small_floats.py"""

import numpy as np

print("64 bits:", 0.1)
print("32 bits:", float(np.float32(0.1)))
print("16 bits:", float(np.float16(0.1)))
print("2048 + 1 with 16 bits:", float(np.float16(2048) + np.float16(1)))
