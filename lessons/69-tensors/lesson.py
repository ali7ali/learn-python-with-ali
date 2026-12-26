"""Lesson 69: a first look at PyTorch tensors. Run: uv run --group ai lesson.py"""

import numpy as np
import torch

# Step 1: a tensor is an array with another name
t = torch.tensor([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])
print(t.shape, t.sum(), t.mean(dim=0))

# Step 2: from NumPy and back. Copy or view?
a = np.array([1, 2, 3])
shared = torch.from_numpy(a)
copy = torch.tensor(a)
a[0] = 99
print(shared, copy)
print(shared.numpy(), t.sum().item(), t[0].tolist())

# Step 3: dtype. NumPy makes float64, PyTorch float32
x = np.array([[1.0, 2.0, 3.0]])
print(x.dtype, torch.from_numpy(x).dtype, t.dtype)
weights = torch.ones(3, 2)
try:
    torch.from_numpy(x) @ weights
except RuntimeError as error:
    print(error)
print(torch.from_numpy(x).float() @ weights)

# Step 4: shapes
try:
    t @ t
except RuntimeError as error:
    print(error)
print((t @ t.T).shape, t.reshape(3, 2).shape, t[None].shape)
pictures = torch.zeros(8, 28, 28, 3)
print(pictures.permute(0, 3, 1, 2).shape)

# Step 5: which device?
found = torch.accelerator.is_available()
device = torch.accelerator.current_accelerator() if found else torch.device("cpu")
print(device)
t = t.to(device)
weights = weights.to(device)
print((t @ weights).device)

# Step 6: the most famous error. "meta" is a device without memory, so this works on every computer
far = torch.ones(3, 2, device="meta")
try:
    torch.ones(3, 2) + far
except RuntimeError as error:
    print(str(error).splitlines()[0])
