"""Lesson 68: from a formula to code. Run: uv run lesson.py"""

import math

import numpy as np

# Step 1: the big S means a loop that adds
x = np.array([2.0, 4.0, 9.0])
total = 0.0
for i in range(len(x)):
    total += x[i]
print(total, x.sum())

# Step 2: the mean of the squared differences
y = np.array([3.0, 5.0, 2.0])  # the right answers
p = np.array([2.0, 5.0, 4.0])  # the guesses
total = 0.0
for i in range(len(y)):
    total += (y[i] - p[i]) ** 2
print(total / len(y), ((y - p) ** 2).mean())

# Step 3: the big P means a loop that multiplies
chances = np.array([0.5, 0.2, 0.5])
result = 1.0
for i in range(len(chances)):
    result *= chances[i]
print(result, chances.prod())
many = np.full(2000, 0.5)
print(many.prod(), np.log(many).sum())

# Step 4: two places below. The row, then the column
A = np.array([[1.0, 2.0], [3.0, 4.0]])
B = np.array([[5.0, 6.0], [7.0, 8.0]])
C = np.zeros((2, 2))
for i in range(2):
    for j in range(2):
        for k in range(2):
            C[i, j] += A[i, k] * B[k, j]
print(C.tolist(), (A @ B).tolist())


# Step 5: softmax, from the inside to the outside
def softmax_loop(x):
    powers = [math.exp(value) for value in x]
    return [power / sum(powers) for power in powers]


def softmax(x):
    powers = np.exp(x)
    return powers / powers.sum()


scores = np.array([2.0, 1.0, 0.1])
print(np.round(softmax_loop(scores), 3), np.round(softmax(scores), 3))

# Step 6: check both versions with many random numbers
rng = np.random.default_rng(0)
for _ in range(1000):
    numbers = rng.normal(size=rng.integers(1, 20))
    assert np.allclose(softmax_loop(numbers), softmax(numbers))
print("1000 checks passed")
