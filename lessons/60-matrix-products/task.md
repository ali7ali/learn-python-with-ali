# Lesson 60: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Which products work, and what is the shape? `(2, 3) @ (3, 5)`, `(2, 3) @ (2, 3)`, `(8, 2, 3) @ (3, 4)`. First on paper! | Check with `np.ones(first) @ np.ones(second)`. | `(2, 5)`, no, `(8, 2, 4)` |
| 2. Three words are rows with two numbers: `[3, 4]`, `[6, 8]`, `[-4, 3]`. How alike is each pair? | Divide every row by its length. Then `unit @ unit.T`. | 1 for the first two words, 0 for the others |
| 3. Calculate the same with `einsum`. | `"ad,bd->ab"` | The same table |

## Harder, optional

4. Write `a @ b` with three normal loops. How much slower is it for two tables with 100 x 100 numbers?
5. With `rearrange`, cut a picture with 28 x 28 pixels into 16 small pictures with 7 x 7 pixels.
