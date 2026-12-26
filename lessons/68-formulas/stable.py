"""The formula is right, but the computer has limits. Run: uv run stable.py"""

import numpy as np


def softmax(x):
    powers = np.exp(x)
    return powers / powers.sum()


def safe_softmax(x):
    powers = np.exp(x - x.max())
    return powers / powers.sum()


large = np.array([1000.0, 1001.0])
with np.errstate(all="ignore"):
    print(softmax(large))
print(np.round(safe_softmax(large), 3))
