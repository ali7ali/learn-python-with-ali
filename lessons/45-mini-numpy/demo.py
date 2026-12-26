"""Lesson 45: use the mini NumPy. Run: uv run demo.py"""

from mininp import Array

a = Array([[1, 2, 3], [4, 5, 6]])
print(a.shape, a.data)
print(a)
print(a[1, 2], a[1], a[-1, 0])
print(a + a)
print(a * 10)

b = Array([[1, 0], [0, 1], [1, 1]])
print(a @ b, (a @ b).shape)
print(a.T)

for broken in [
    lambda: Array([[1, 2], [3]]),
    lambda: a[5],
    lambda: a + b,
    lambda: a @ a,
]:
    try:
        broken()
    except (ValueError, IndexError) as error:
        print(f"{type(error).__name__}: {error}")

# A layer of a neural network: two examples, three inputs, two outputs
x = Array([[1.0, 2.0, 3.0], [0.0, 1.0, 0.0]])
weights = Array([[0.5, -1.0], [1.0, 0.0], [0.0, 2.0]])
print(x @ weights)

# The surprise
p, q, r = Array([[0.1]]), Array([[0.2]]), Array([[0.3]])
print((p @ q) @ r == p @ (q @ r))
print((p @ q) @ r, p @ (q @ r))
print(((p @ q) @ r).isclose(p @ (q @ r)))
