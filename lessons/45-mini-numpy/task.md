# Lesson 45: tasks

Work in this folder. The answers are in `answers.md`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. `a - b` and `a - 5`. Write the test first, and see it fail. | `__sub__`, with two lines and `combine`. | `a - a == a * 0` is true |
| 2. `a.sum()` and `a.mean()` for all the numbers. | All the numbers are in `self.data`. | `21` and `3.5` for our table `a` |
| 3. `a.reshape(2, 3)`. | `def reshape(self, *shape):` and `from_flat`. The check is already there. | `Array([[1, 2, 3], [4, 5, 6]])` from a flat array with 6 numbers |

## Harder, optional

4. Why does `5 - a` not work yet? Which method is missing, and what is different from plus?
5. `a.sum(axis=0)`: the sum of every column. Compare your result with the real NumPy.
