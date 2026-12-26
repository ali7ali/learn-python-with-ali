"""Lesson 68: answers to the tasks. Try first."""

import numpy as np

rng = np.random.default_rng(1)

# Task 1: the length of a vector
x = np.array([3.0, 4.0])
total = 0.0
for i in range(len(x)):
    total += x[i] ** 2
print(total**0.5, np.sqrt((x**2).sum()), np.linalg.norm(x))

# Task 2: the variance
mean = x.sum() / len(x)
total = 0.0
for i in range(len(x)):
    total += (x[i] - mean) ** 2
print(total / len(x), ((x - x.mean()) ** 2).mean(), x.var())


# Task 3: one layer of a neural network. y_i = (sum over j of W_ij x_j) + b_i
def layer_loop(W, x, b):
    y = np.zeros(W.shape[0])
    for i in range(W.shape[0]):
        for j in range(W.shape[1]):
            y[i] += W[i, j] * x[j]
        y[i] += b[i]
    return y


W, x, b = rng.normal(size=(3, 2)), rng.normal(size=2), rng.normal(size=3)
print(np.allclose(layer_loop(W, x, b), W @ x + b))
