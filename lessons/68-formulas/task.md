# Lesson 68: tasks

The answers are in `answers.py`. Write the loop first, then the NumPy version, and compare them.

| Task | Formula in words | Hint | You should see |
| --- | --- | --- | --- |
| 1. The length of a vector | the square root of ( Σ over i of x_i squared ) | `np.sqrt`, and check it with `np.linalg.norm(x)` | `5.0` for `[3, 4]` |
| 2. The variance | 1/n · Σ over i of ( x_i - mean ) squared | calculate the mean first, then check it with `x.var()` | `0.25` for `[3, 4]` |
| 3. One layer of a neural network | y_i = ( Σ over j of W_ij · x_j ) + b_i | two loops, for i and for j. With NumPy: `W @ x + b` | `True` from `np.allclose` |

## Harder, optional

4. Write softmax for a whole batch, one row for each example. Which `axis`, and why `keepdims=True`?
5. Take a formula from one of your other courses, and do the same four moves.
