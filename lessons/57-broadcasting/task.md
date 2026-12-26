# Lesson 57: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Which pairs fit together? `(5, 4)` and `(4,)`, `(5, 4)` and `(5,)`, `(5, 1)` and `(1, 4)`. First on paper! | Check with `np.broadcast_shapes((5, 1), (1, 4))`. | `(5, 4)`, no, `(5, 4)` |
| 2. The multiplication table from 1 to 5, in one line. | A column times a row: `numbers[:, None] * numbers`. | The last row is `[ 5 10 15 20 25]` |
| 3. Shop one makes everything 10 % cheaper, shop two 50 %. | `factor = np.array([0.9, 0.5])` needs one more dimension. | `[ 9. 18. 27.]` and `[20. 25. 30.]` |

## Harder, optional

4. You have 4 points with 2 numbers each, shape `(4, 2)`. Calculate the distance of every pair, without a loop. The result has the shape `(4, 4)`.
5. Write a function `loss(guess, right)` that stops with a clear message if the shapes are not equal.
