"""Attention from lesson 60: NumPy and PyTorch give the same. Run: uv run --group ai same.py"""

import numpy as np
import torch
from torch.nn import functional as F

rng = np.random.default_rng(0)
words = rng.normal(size=(2, 10, 16)).astype(np.float32)  # 2 texts, 10 words, 16 numbers

# NumPy
scores = words @ words.swapaxes(-1, -2) / np.sqrt(16)
powers = np.exp(scores - scores.max(axis=-1, keepdims=True))
by_hand = powers / powers.sum(axis=-1, keepdims=True) @ words

# PyTorch
t = torch.from_numpy(words)
scores = t @ t.transpose(-1, -2) / 16**0.5
step_by_step = torch.softmax(scores, dim=-1) @ t
one_line = F.scaled_dot_product_attention(t, t, t)

print(by_hand.shape, step_by_step.shape, one_line.shape)
print(np.allclose(by_hand, step_by_step.numpy(), atol=1e-5))
print(torch.allclose(step_by_step, one_line, atol=1e-5))
