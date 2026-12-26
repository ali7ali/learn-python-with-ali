"""Attention in five lines. Run: uv run attention.py"""

import numpy as np


def softmax(scores):
    powers = np.exp(scores - scores.max(axis=-1, keepdims=True))
    return powers / powers.sum(axis=-1, keepdims=True)


def attention(queries, keys, values):
    """Every word looks at all the words, and mixes their values."""
    size = keys.shape[-1]
    scores = queries @ keys.swapaxes(-1, -2) / np.sqrt(size)
    weights = softmax(scores)
    return weights @ values, weights


rng = np.random.default_rng(0)
queries, keys, values = rng.normal(size=(3, 32, 10, 64))  # 32 texts, 10 words, 64 numbers
mixed, weights = attention(queries, keys, values)
print(weights.shape, mixed.shape)
print(weights[0, 0].sum().round(6))
