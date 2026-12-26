"""Softmax: from scores to chances. Run: uv run softmax.py"""

import numpy as np


def softmax(scores, axis=-1):
    """Every group of numbers along the axis becomes positive, with the sum 1."""
    shifted = scores - scores.max(axis=axis, keepdims=True)  # keeps exp small
    powers = np.exp(shifted)
    return powers / powers.sum(axis=axis, keepdims=True)


# 2 texts, and a score for each of 3 possible next words
scores = np.array([[2.0, 1.0, 0.0], [0.0, 0.0, 0.0]])

if __name__ == "__main__":
    good = softmax(scores)
    print(np.round(good, 2), good.sum(axis=-1))

    wrong = softmax(scores, axis=0)
    print(np.round(wrong, 2), np.round(wrong.sum(axis=-1), 2))
