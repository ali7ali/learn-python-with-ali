# Lesson 13: tasks

Guess first. Then run the code. The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. `scores = [70, 95, 80, 60, 88]`. Show the three best scores, the best one first. | `sorted(scores, reverse=True)`, and then a slice. | `[95, 88, 80]` |
| 2. `losses = [0.9, 0.6, 0.7, 0.4, 0.5]`. Make a list with the best loss so far after every epoch. | Start with `best = losses[0]` and an empty list. `min(best, loss)` helps. | `[0.9, 0.6, 0.6, 0.4, 0.4]` |
| 3. `grades = [[8, 10, 9], [6, 7, 8]]`. Print the average of every row. | `for row in grades:`. Then `sum(row)` and `len(row)`. | `9.0` and `7.0` |

## Harder, optional

4. `image = [[0, 3, 1], [2, 9, 4]]`. Find the biggest number, and its row and column. Use `enumerate` two times.
