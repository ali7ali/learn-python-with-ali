## 1. The idea

A formula is a short way to write a loop. Translate it in four moves:

1. Read it from the inside to the outside.
2. Write it as a loop. This version is slow, but close to the formula.
3. Write it with NumPy.
4. Let both versions check each other with random numbers.

## 2. A small dictionary

| Formula | Read it as | Python |
| --- | --- | --- |
| x with a small i | number i of x | `x[i]` |
| A with small i, j | row i, column j | `A[i, j]` |
| Σ | a loop that adds, starts at 0 | `x.sum()` |
| Π | a loop that multiplies, starts at 1 | `x.prod()` |
| 1/n Σ | the mean | `x.mean()` |
| exp(x) | e to the power of x | `np.exp(x)` |
| log(x) | the natural logarithm | `np.log(x)` |

Formulas count from 1. Python counts from 0.

## 3. The mean squared error

```python
total = 0.0
for i in range(len(y)):
    total += (y[i] - p[i]) ** 2
total / len(y)

((y - p) ** 2).mean()  # the same
```

## 4. Two letters: the matrix product

`C[i, j]` = Σ over k of `A[i, k] * B[k, j]`

Letters that also stand on the left side are the loops outside. A letter that stands only on the right side is the letter we add over.

## 5. Softmax

```python
def softmax(x):
    powers = np.exp(x)
    return powers / powers.sum()
```

With large numbers, `np.exp` gets too large. `np.exp(x - x.max())` gives the same result and is safe. See `stable.py`.

## 6. Why we add logarithms

2000 chances of 0.5 multiplied are too small for a float: the result is `0.0`. The sum of the logarithms is about -1386, and that is easy.

## 7. In AI: cross-entropy

```python
-np.log(p[np.arange(n), y]).mean()
```

In every row, take the chance of the right next word. Then the logarithm, the mean, and a minus. A small number is good. See `loss.py`.
