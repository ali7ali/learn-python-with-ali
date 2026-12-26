# Lesson 58: tasks

The answers are in `answers.py`. Use `points = np.array([[80, 90, 70], [60, 50, 100], [75, 85, 95]])`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Which student has the best mean? Which test was the hardest? | `points.mean(axis=...)`, then `argmax` and `argmin`. | `2 0` |
| 2. How far is every student from the mean of the test? | `points - points.mean(axis=0)` | Every column has the sum 0 |
| 3. Ten pictures with 4 x 4 pixels and 3 colors: one mean for each color. | You can give several axes: `axis=(0, 1, 2)`. | `[1. 2. 3.]` |

## Harder, optional

4. Write softmax as a function. Then try it with the scores `[1000, 1001]`. What goes wrong? Subtract the largest score first.
5. Which axis goes away in `points.max(axis=-1)`? Check it with the shape.
