# Lesson 41: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Give the class `Model` from lesson 40 a `__repr__`. | Return an f-string that looks like the line that made the object. | `Model(weight=2, bias=1)` |
| 2. `Vector([1, 2]) * 3` and `3 * Vector([1, 2])`. | `__mul__` for the first one, and `__rmul__` for the second one. | `Vector([3, 6]) Vector([3, 6])` |
| 3. A class `Pipeline` that gets a list of functions. Calling it sends a value through all of them. | A loop in `__call__`. Each result is the input of the next step. | `['hello', 'ai', 'world']` |

## Harder, optional

4. Let `a[0]` return a number, but `a[1:]` a new `Vector`. Hint: `isinstance(index, slice)`.
5. Write `__add__` so that a vector plus a number works too.
