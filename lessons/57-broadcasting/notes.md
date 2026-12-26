## 1. The question

`(2, 3) + (3,)` works. `(2, 3) + (2,)` gives an error. And `(3, 1) - (3,)` works, but the result is wrong. Why?

## 2. The six steps

| Step | What we learn |
| --- | --- |
| 1. One number | It is used for every place |
| 2. One row | It is used for every row |
| 3. The rule | Read the shapes from the right |
| 4. One column | `None` adds a dimension |
| 5. Pairs | Everybody with everybody |
| 6. The bug | A wrong result without an error |

## 3. The rule

Write the shapes below each other, and begin **on the right**. In every place, both sizes are equal, or one of them is 1, or it's missing.

| Shapes | Result |
| --- | --- |
| `(2, 3)` and `(3,)` | `(2, 3)` |
| `(2, 3)` and `(2,)` | Error: 3 and 2 |
| `(2, 3)` and `(2, 1)` | `(2, 3)` |
| `(3, 1)` and `(3,)` | `(3, 3)` |
| `(32, 10, 64)` and `(10, 64)` | `(32, 10, 64)` |

NumPy doesn't really copy the numbers in the memory. It only reads them again.

## 4. One number for each row

```python
import numpy as np

prices = np.array([[10, 20, 30], [40, 50, 60]])
per_shop = np.array([100, 200])  # (2,)
print(prices + per_shop[:, None])  # (2, 3) + (2, 1)
```

## 5. The silent bug

```python
right = np.array([1.0, 2.0, 3.0])  # (3,)
guess = np.array([[1.0], [2.0], [3.0]])  # (3, 1)
print(((guess - right) ** 2).mean())  # 1.33, but it should be 0!
print(((guess[:, 0] - right) ** 2).mean())  # 0.0
```

Every guess was compared with every right answer: 9 differences instead of 3.

## 6. In AI

Broadcasting adds the place of each word to a whole batch of texts: `(32, 10, 64) + (10, 64)`.

And one line protects you from the silent bug:

```python
assert guess.shape == right.shape
```

## 7. Common mistakes

| Mistake | Better |
| --- | --- |
| Read the shapes from the left | From the right |
| `guess - right` with `(3, 1)` and `(3,)` | `guess[:, 0] - right` |
| Think that `(3,)` is a column | `x[:, None]` makes a column |
| No check | `assert a.shape == b.shape` |

## 8. Your turn

1. Which pairs of shapes fit together? First on paper.
2. Make the multiplication table in one line.
3. 10 % less in shop one, 50 % less in shop two.

## 9. Check yourself

1. Do `(8, 1, 6)` and `(7, 1)` fit together? What is the result?
2. What is the shape of `x[:, None]`, if `x` has the shape `(5,)`?
3. Why is an error better than the silent bug?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. Yes: `(8, 7, 6)`. 2. `(5, 1)`. 3. You see an error at once. A wrong number can stay in your work for weeks.

## Read more

- [NumPy: broadcasting](https://numpy.org/doc/stable/user/basics.broadcasting.html)
