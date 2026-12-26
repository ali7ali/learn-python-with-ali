"""Lesson 69: answers to the tasks. Try first."""

import numpy as np
import torch

# Task 1: a picture with whole numbers from 0 to 255
picture = np.random.default_rng(0).integers(0, 256, size=(28, 28, 3), dtype=np.uint8)
t = torch.from_numpy(picture).float() / 255
t = t.permute(2, 0, 1)[None]
print(t.shape, t.dtype, bool(t.max() <= 1))

# Task 2: repair three errors
x = torch.from_numpy(np.ones((4, 3)))  # float64
weights = torch.ones(2, 3)
print((x.float() @ weights.T).shape)


# Task 3: a function that says everything about a tensor
def describe(t: torch.Tensor) -> str:
    return f"{tuple(t.shape)} {t.dtype} {t.device} {t.numel() * t.element_size()} bytes"


print(describe(torch.zeros(32, 10, 64)))
