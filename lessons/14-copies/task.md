# Lesson 14: tasks

Always guess first what Python will print. The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. `first = [1, 2, 3]`. Make `second` with a 4 at the end. `first` has to stay as it is. | Copy first, then `append`. | `[1, 2, 3] [1, 2, 3, 4]` |
| 2. Build a table with two rows of three zeros. Then change one number. Only one row may change. | Start with `grid = []`, and append a new row in a loop. | `[[1, 0, 0], [0, 0, 0]]` |
| 3. `layers = [[64, 32], [10]]`. Save them, and then add 16 to the first inner list. | Which copy goes down to the inner lists? | `[[64, 32], [10]]` in the backup |

## Harder, optional

4. `a = [1]`, `b = a`, `a += [2]`. And then `a = 1`, `b = a`, `a += 2`. What is `b` in both cases? Explain the difference.
