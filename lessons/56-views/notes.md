## 1. The question

You change three numbers in a small part, and the large array changes, too. Is that a bug?

## 2. The six steps

| Step | What we learn |
| --- | --- |
| 1. Slices | First the row, then the column |
| 2. Masks | Only what is true |
| 3. Lists | Take any places, in any order |
| 4. View or copy | Which one shares the memory? |
| 5. Reshape | The same numbers, a new shape |
| 6. Transpose | Rows become columns |

## 3. Take a part

```python
import numpy as np

table = np.arange(12).reshape(3, 4)
print(table[1, 2])  # 6: row 1, column 2
print(table[1])  # [4 5 6 7]: a row
print(table[:, 1])  # [1 5 9]: a column
print(table[[2, 0]])  # row 2, then row 0

temps = np.array([21, 38, 25, -99, 30])
print(temps[temps > 24])  # [38 25 30]
print(temps[(temps > 20) & (temps < 30)])  # [21 25]
```

With masks, use `&`, `|` and `~`, and put brackets around each condition.

## 4. View or copy?

| Code | What you get |
| --- | --- |
| `a[:3]`, `a[:, 1]` | A **view**: it shares the memory |
| `a[[0, 1]]`, `a[a > 2]` | A **copy** |
| `a[:3].copy()` | A copy, because you asked for it |

Check it with `np.shares_memory(a, part)`.

Careful: `a[a > 2] = 0` still changes `a`. Here you write into `a` directly.

## 5. Reshape and transpose

| Code | Result |
| --- | --- |
| `np.arange(6).reshape(2, 3)` | `[[0 1 2] [3 4 5]]` |
| `np.arange(6).reshape(3, -1)` | 3 rows, NumPy calculates the 2 |
| `table.reshape(-1)` | One long row |
| `table.T` | `(3, 4)` becomes `(4, 3)`, and rows become columns |

Reshape keeps the order of the numbers. Transpose turns the table. Both give a view when they can.

## 6. In AI: cut a batch out of the data

```python
pictures = np.arange(24).reshape(6, 2, 2)
labels = np.arange(6)
order = np.array([4, 0, 5, 2, 1, 3])  # a mixed order
for start in range(0, len(order), 2):
    chosen = order[start : start + 2]
    print(pictures[chosen].shape, labels[chosen])
```

Use the same order for pictures and labels. If not, the model learns nonsense.

## 7. Common mistakes

| Mistake | Better |
| --- | --- |
| Change a slice, and forget that it's a view | `a[:3].copy()` |
| `a[a > 2 and a < 9]` | `a[(a > 2) & (a < 9)]` |
| `table.reshape(4, 3)` to turn a table | `table.T` |
| `table[1]` for a column | `table[:, 1]` |

## 8. Your turn

1. Take the last column, and every second row.
2. Cut off the border.
3. Write a function that leaves the original alone.

## 9. Check yourself

1. Is `table[:, 0]` a view or a copy?
2. What does `np.arange(12).reshape(3, -1).shape` give?
3. Why does `and` not work between two masks?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. A view. 2. `(3, 4)`. 3. `and` wants one yes or no, but a mask has many.

## Read more

- [Indexing on ndarrays](https://numpy.org/doc/stable/user/basics.indexing.html)
- [Copies and views](https://numpy.org/doc/stable/user/basics.copies.html)
