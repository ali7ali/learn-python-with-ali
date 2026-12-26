## 1. The question

We sort the losses and print the result. Why is it `None`?

```python
losses = [0.90, 0.52, 0.31, 0.35]
ranking = losses.sort()
print(ranking)  # None
```

`sort` changes the list that you have. It does not make a new one, so it gives back `None`.

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. Create | Many values, one name. The index starts at 0. | `losses[0]`, `losses[-1]`, `len(losses)` |
| 2. Slice | A slice is a new list. The stop is not included. | `losses[1:3]` |
| 3. Change | A list is **mutable**, a string is **immutable**. | `losses[0] = 0.95` |
| 4. Grow | Add at the end, take the last one out. | `history.append(0.3)`, `history.pop()` |
| 5. Sort | A new list, or change the old one. | `sorted(scores)`, `scores.sort()` |
| 6. Table | A list of lists: first the row, then the column. | `image[0][1]` |

## 3. Change the list, or make a new one?

| Changes the list, gives back `None` | Makes something new, the list stays |
| --- | --- |
| `a.append(5)` adds one value | `a + [5]` |
| `a.extend([5, 6])` adds many values | `a + [5, 6]` |
| `a.sort()` | `sorted(a)` |
| `a.reverse()` | `a[::-1]` |
| `a.insert(0, 5)`, `a.remove(5)` | |

`a.pop()` is special: it changes the list, and it also gives you the value that it took out.

## 4. Collect a list in a loop

```python
history = []  # start before the loop
for loss in [0.9, 0.5, 0.3]:
    history.append(loss)  # add inside
print(history)  # use it after
```

## 5. In AI

| Data | As a list |
| --- | --- |
| A token | A list of numbers, called a **vector** |
| A gray image | A list of rows, called a **matrix** |
| A color image | Three tables: red, green and blue |

Later you use NumPy for this. It is much faster for many numbers, and the index and the slice look almost the same.

## 6. Common mistakes

| Mistake | Fix |
| --- | --- |
| `best = losses.sort()` gives `None` | `best = sorted(losses)` |
| `history.append([0.2, 0.1])` adds a list inside the list | `history.extend([0.2, 0.1])` |
| `image[0, 1]` | `image[0][1]` |
| Removing values while you loop over the same list | Collect the good ones in a new list |

## 7. Your turn

1. Show the three best scores of `[70, 95, 80, 60, 88]`, the best one first.
2. Keep the best loss so far after every epoch: `[0.9, 0.6, 0.7, 0.4, 0.5]`.
3. Print the average of every row in `[[8, 10, 9], [6, 7, 8]]`.

## 8. Check yourself

1. What does `[1, 2, 3, 4][1:3]` give?
2. What does `print([3, 1, 2].sort())` show?
3. `grid = [[1, 2], [3, 4]]`. What is `grid[1][0]`?

## Answers

**Tasks:** 1. `[95, 88, 80]`. 2. `[0.9, 0.6, 0.6, 0.4, 0.4]`. 3. `9.0` and `7.0`.

**Check yourself:** 1. `[2, 3]`. 2. `None`. 3. `3`.

## Read more

- [Lists in the Python tutorial](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists)
- [Sorting guide](https://docs.python.org/3/howto/sorting.html)
