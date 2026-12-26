## 1. The question

Two students, three tests. You want the mean of each student, and then the mean of each test. Which axis is it, 0 or 1?

## 2. The six steps

| Step | What we learn |
| --- | --- |
| 1. All | One number for everything |
| 2. axis=0 | The first size goes away |
| 3. axis=1 | The second size goes away |
| 4. keepdims | The size becomes 1, and doesn't go away |
| 5. Spread | Mean, median, and standard deviation |
| 6. Scale | The same scale for every column |

## 3. The axis you name goes away

```python
import numpy as np

points = np.array([[80, 90, 70], [60, 50, 100]])  # (2, 3)
print(points.sum())  # 450
print(points.sum(axis=0))  # [140 140 170], shape (3,): each test
print(points.sum(axis=1))  # [240 210], shape (2,): each student
print(points.argmax(axis=1))  # [1 2]: the place of the best test
```

`axis=-1` is always the last one.

## 4. keepdims

`points / points.sum(axis=1)` gives an error: `(2, 3)` and `(2,)` don't fit together.

```python
total = points.sum(axis=1, keepdims=True)  # (2, 1)
print(points / total)  # each row now has the sum 1
```

## 5. Mean, median, and spread

| Numbers | Mean | Median |
| --- | --- | --- |
| 3, 3, 4, 4, 5, 101 | 20.0 | 4.0 |

One very large number pulls the mean up. The median stays in the middle.

The **standard deviation** says how far the numbers are from the mean: 0.82 for 4, 5, 6, and 4.08 for 0, 5, 10.

The same scale for every column:

```python
scaled = (people - people.mean(axis=0)) / people.std(axis=0)
```

## 6. In AI: from scores to chances

```python
powers = np.exp(scores)
chances = powers / powers.sum(axis=-1, keepdims=True)
```

This is called **softmax**. Every row has the sum 1.

## 7. Common mistakes

| Mistake | Better |
| --- | --- |
| `axis=1` for each test | `axis=0`: the students go away |
| `x / x.sum(axis=1)` | `x.sum(axis=1, keepdims=True)` |
| One mean for all the columns | `x.mean(axis=0)` |
| Only the mean | Look at the median, too |

## 8. Your turn

1. Find the best student, and the hardest test.
2. How far is every student from the mean of the test?
3. Calculate one mean for each color.

## 9. Check yourself

1. `x` has the shape `(10, 3)`. What is the shape of `x.mean(axis=0)`?
2. And with `keepdims=True`?
3. Why do we use the mean of each column to scale, and not one mean for the whole table?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. `(3,)`. 2. `(1, 3)`. 3. The columns can have different units, for example years and money.

## Read more

- [NumPy: statistics](https://numpy.org/doc/stable/reference/routines.statistics.html)
