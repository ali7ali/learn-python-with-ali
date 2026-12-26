## 1. The question

You add up a large table, row by row. Then column by column. The same numbers, the same sum, but the second one is about 25 times slower. Why?

## 2. The six steps

| Step | What we learn |
| --- | --- |
| 1. One row | There is no table in memory |
| 2. Strides | How many bytes to the next one |
| 3. Transpose | Nothing moves |
| 4. Order | Rows first, or columns first |
| 5. Neighbors | Why they are fast |
| 6. memmap | A file that is larger than your memory |

## 3. Strides

```python
import numpy as np

table = np.arange(6, dtype=np.int64).reshape(2, 3)
print(table.strides)  # (24, 8)
print(table.T.strides)  # (8, 24)
print(np.shares_memory(table, table.T))  # True
```

The numbers are one long row of bytes. The strides say: 24 bytes to the next row, and 8 to the next column.

place = row x 24 + column x 8

So a transpose is almost free. NumPy only changes the strides, and moves no number.

## 4. Why are neighbors fast?

The processor doesn't take one number from the memory. Most processors take 64 bytes at once, so 8 numbers with 8 bytes. If you use the neighbors next, they are already there. If you jump, you wait again and again.

| 200 parts of a large table | Time |
| --- | --- |
| 200 rows | 0.5 ms |
| 200 columns | 13 ms |

## 5. memmap: read only what you need

```python
tokens.astype(np.uint16).tofile(path)  # 100 MB on the disk
data = np.memmap(path, dtype=np.uint16, mode="r")
print(data.shape)  # (50000000,)
print(data[123_456])  # only this part is read
```

The file has no type inside. So you must give the same `dtype` again.

## 6. In AI: training data for a language model

```python
starts = rng.integers(0, len(data) - 8, size=4)
batch = np.stack([data[start : start + 8] for start in starts])
print(batch.shape)  # (4, 8)
```

`uint16` has room for 65,536 different tokens. If the vocabulary is larger, use `uint32`.

## 7. Common mistakes

| Mistake | Better |
| --- | --- |
| A loop down the columns | A loop over the rows, or `sum(axis=...)` |
| `np.memmap(path)` | Give the right `dtype` |
| Read the whole file | `np.memmap(path, ...)` |
| `int64` for tokens | `uint16`: 4 times smaller |

## 8. Your turn

1. Guess the strides of an array with three dimensions.
2. Find a number by hand.
3. What is a step of zero bytes?

## 9. Check yourself

1. A `float32` table has the shape `(10, 100)`. What are the strides?
2. Is a transpose of one million numbers slow?
3. What happens if you open a `uint16` file with `int64`?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. `(400, 4)`. 2. No, only the strides change. 3. No error, but nonsense numbers, and only a quarter as many.

## Read more

- [The N-dimensional array](https://numpy.org/doc/stable/reference/arrays.ndarray.html)
- [numpy.memmap](https://numpy.org/doc/stable/reference/generated/numpy.memmap.html)
