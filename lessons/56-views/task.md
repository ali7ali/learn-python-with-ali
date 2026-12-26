# Lesson 56: tasks

The answers are in `answers.py`. Start with `table = np.arange(20).reshape(4, 5)`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Take the last column. Then take every second row. | `-1` works here, too, and a step, as with lists: `::2`. | `[ 4  9 14 19]`, then the rows that begin with 0 and 10 |
| 2. Cut off the border: without the first and last row, and without the first and last column. | `table[1:-1, ...]` | `[[ 6  7  8] [11 12 13]]` |
| 3. Write a function that changes negative numbers to 0, and leaves the original alone. | First `copy()`, then a mask. | `[3 0 4 0]`, and the original still has -1 and -5 |

## Harder, optional

4. Turn a picture upside down, and then mirror it. You only need slices with the step -1.
5. Is `table.T[0]` a view of `table`? Guess first, then ask `np.shares_memory`.
