## 1. The question

Every calculation in AI goes through arrays. What happens inside one? We build a small one ourselves.

## 2. The six steps

| Step | What we do | Idea from lesson |
| --- | --- | --- |
| 1. Shape | One flat list, and a tuple | 15, 24 |
| 2. Index | `a[1, 2]` | 41 |
| 3. Plus | Number by number | 23, 41 |
| 4. Row x column | `a @ b` | 41, 42 |
| 5. Tests | The rules of math, and the real NumPy | 34 |
| 6. The surprise | Floats are not exact | 4 |

## 3. The project

| File | Job |
| --- | --- |
| `src/mininp/array.py` | The class `Array` |
| `tests/test_array.py` | 48 tests |
| `demo.py` | Everything from the video |
| `speed.py` | Our class against NumPy |

Start it in the folder `45-mini-numpy`:

```
uv run pytest
uv run demo.py
```

## 4. Where is the number?

The numbers of `[[1, 2, 3], [4, 5, 6]]` stand in one line: 1 2 3 4 5 6. The shape is (2, 3).

`a[1, 2]` is at the position `row * columns + column` = 1 * 3 + 2 = 5. There is the 6.

## 5. The at sign

| Left | Right | Result |
| --- | --- | --- |
| (2, **3**) | (**3**, 2) | (2, 2) |
| (2, **3**) | (**2**, 3) | An error: 3 is not 2 |
| (n, **k**) | (**k**, m) | (n, m) |

The two numbers in the middle must be the same. The two on the outside give the new shape. One number of the result is one row times one column: multiply the pairs, and add everything.

## 6. The rules that we test

| Rule | True for tables? |
| --- | --- |
| `(a @ b) @ c == a @ (b @ c)` | Yes, with whole numbers |
| `(a @ b).T == b.T @ a.T` | Yes |
| `a @ b == b @ a` | Normally no |

With floats, compare with `isclose`. NumPy has `np.allclose`.

## 7. In AI: one layer

`x @ weights` is the heart of a layer. x has one row for each example, and the weights have one column for each output. On our computer, two tables with 200 rows and columns take about 500 ms with our class, and less than 1 ms with NumPy.

## 8. Common mistakes

| Mistake | Fix |
| --- | --- |
| `x * weights` | `x @ weights` |
| `weights @ x` | Look at the shapes |
| `a == b` with floats | `a.isclose(b)` |
| Our class in real work | `import numpy as np` |

## 9. Your turn

1. Minus, with a test first.
2. The sum and the mean of all the numbers.
3. `reshape`: a new shape for the same numbers.

## 10. Check yourself

1. Which shape has (5, 7) @ (7, 3)?
2. At which position in the flat list is `a[2, 0]`, if the shape is (3, 4)?
3. Why do the tests use whole numbers?

## Answers

**Tasks:** see `answers.md`.

**Check yourself:** 1. (5, 3). 2. 2 * 4 + 0 = 8. 3. They are exact, so we can compare with `==`.

## Read more

- [NumPy: the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html)
- [How NumPy keeps an array in memory](https://numpy.org/doc/stable/reference/arrays.ndarray.html#internal-memory-layout-of-an-ndarray)
