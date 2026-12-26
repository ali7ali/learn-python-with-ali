"""Lesson 60: matrix products and einsum. Run: uv run lesson.py"""

import numpy as np
from einops import rearrange

# Step 1: how much does each person pay in each shop?
baskets = np.array([[2, 1, 0], [0, 3, 1]])  # 2 people, 3 products
prices = np.array([[3, 4], [5, 4], [10, 8]])  # 3 products, 2 shops
print(baskets @ prices)
print(2 * 3 + 1 * 5 + 0 * 10)

# Step 2: the shapes
print(baskets.shape, prices.shape, (baskets @ prices).shape)
try:
    baskets @ baskets
except ValueError as error:
    print(error)

# Step 3: star or at?
a = np.array([[1, 2], [3, 4]])
b = np.array([[10, 0], [0, 10]])
print(a * b)
print(a @ b)

# Step 4: many tables at once
many = np.ones((32, 10, 64))  # 32 texts, 10 words, 64 numbers
weights = np.ones((64, 16))
print((many @ weights).shape)
print((many @ many.swapaxes(1, 2)).shape)

# Step 5: einsum. Every dimension gets a letter
print(np.einsum("pi,is->ps", baskets, prices))
print(np.einsum("pi->p", baskets))
print(np.einsum("bwd,bvd->bwv", many, many).shape)

# Step 6: einops. Every dimension gets a name
pictures = np.zeros((8, 28, 28, 3))
print(rearrange(pictures, "batch row column color -> batch color row column").shape)
print(rearrange(pictures, "batch row column color -> batch (row column color)").shape)
