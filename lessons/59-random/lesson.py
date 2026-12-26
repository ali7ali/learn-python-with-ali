"""Lesson 59: random numbers and simulation. Run: uv run lesson.py"""

import numpy as np

# Step 1: a generator with a seed
rng = np.random.default_rng(42)
print(rng.integers(1, 7, size=5))
again = np.random.default_rng(42)
print(again.integers(1, 7, size=5))
print(again.integers(1, 7, size=5))

# Step 2: choose
rng = np.random.default_rng(0)
print(rng.random(3).round(2))
print(rng.choice(["tea", "coffee", "juice"], size=4))
print(rng.choice(["tea", "coffee", "juice"], size=4, p=[0.1, 0.8, 0.1]))

# Step 3: shuffle, but keep the pairs
texts = np.array(["cat", "dog", "car", "bus"])
labels = np.array(["animal", "animal", "thing", "thing"])
order = rng.permutation(len(texts))
print(order)
print(texts[order])
print(labels[order])

# Step 4: the normal distribution
heights = rng.normal(loc=170, scale=10, size=100_000)
print(heights.mean().round(1), heights.std().round(1))
near = np.abs(heights - 170) < 10
print(near.mean().round(2))
