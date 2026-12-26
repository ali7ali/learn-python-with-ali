## 1. The question

One million temperatures, from Celsius to Fahrenheit. A list needs 42 ms, an array needs about 1 ms. What is an array?

## 2. The six steps

| Step | What we learn |
| --- | --- |
| 1. Array | `np.array` makes one from a list |
| 2. Shape | How many rows and columns |
| 3. dtype | One type for all the numbers |
| 4. Create | Zeros, ones, and rows of numbers |
| 5. Calculate | A formula for all the numbers at once |
| 6. Speed | How much faster is it? |

## 3. Shape and type

```python
import numpy as np

week = np.array([[21, 25, 30], [22, 26, 31]])
print(week.shape)  # (2, 3): 2 rows, 3 columns
print(week.ndim)  # 2
print(week.size)  # 6
print(week.dtype)  # int64
```

An array has **one** type. `np.array([1, 2.5, 3])` makes three floats.

| dtype | Bytes | For |
| --- | --- | --- |
| `int8` | 1 | -128 to 127 |
| `int64` | 8 | Normal whole numbers |
| `float16` | 2 | Large models |
| `float32` | 4 | Most AI training |
| `float64` | 8 | Normal floats in Python and NumPy |

Small types can overflow without an error: `120 + 120` in `int8` is `-16`.

## 4. Create arrays

| Code | Result |
| --- | --- |
| `np.zeros(3)` | `[0. 0. 0.]` |
| `np.ones((2, 3))` | 2 rows with 3 ones |
| `np.arange(0, 10, 2)` | `[0 2 4 6 8]`, the end is not included |
| `np.linspace(0, 1, 5)` | `[0. 0.25 0.5 0.75 1.]`, the end is included |

## 5. Calculate without a loop

```python
temps = np.array([21.5, 25.0, 30.5])
print(temps * 1.8 + 32)  # [70.7 77.  86.9]
print(temps > 24)  # [False  True  True]
print(np.where(temps > 24, "warm", "cool"))
```

A list is different: `[1, 2] * 2` gives `[1, 2, 1, 2]`.

## 6. In AI: how large is a model?

Memory = numbers x bytes for each number. A model with 7 billion numbers needs 28 GB in `float32`, and 14 GB in `float16`.

A batch of 32 pictures with 28 x 28 pixels has the shape `(32, 28, 28)`.

## 7. Common mistakes

| Mistake | Better |
| --- | --- |
| `np.array(1, 2, 3)` | `np.array([1, 2, 3])` |
| `np.zeros(2, 3)` | `np.zeros((2, 3))` |
| A loop over an array | `temps * 1.8 + 32` |
| `int8` for 100 + 100 | A larger type |

## 8. Your turn

1. Change kilometers to miles.
2. Make a chessboard with 0 and 1.
3. Change a picture to numbers from 0 to 1.

## 9. Check yourself

1. What is the shape of `np.zeros((4, 2))`? How many numbers are in it?
2. Which type has `np.array([1, 2.0])`?
3. How much memory do one billion `float32` numbers need?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. `(4, 2)`, 8 numbers. 2. `float64`. 3. 4 GB.

## Read more

- [NumPy: the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html)
- [Data types](https://numpy.org/doc/stable/user/basics.types.html)
