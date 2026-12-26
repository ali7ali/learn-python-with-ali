# Lesson 25: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. `squares(n)` gives back the first n square numbers. | `yield number**2` | `[1, 4, 9, 16]` for `list(squares(4))` |
| 2. `repeat(items)` goes through the items again and again. | `while True:` and `yield from`. Test it with `islice`. | 7 values: `cat, dog, bird, cat, dog, bird, cat` |
| 3. `windows(tokens, size)` gives back all neighbors. | A slice: `tokens[start : start + size]`. | `[['the', 'cat'], ['cat', 'sat'], ['sat', 'down']]` |

## Harder, optional

4. Change `stream.py`: put `print` into `tokens` and `batches`. In which order do they work?
5. Write `running_average(values)`: a generator that gives back the average so far, after each value.
