## 1. The question

Why does Python print `0.30000000000000004` for `0.1 + 0.2`?

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. Operators | Plus, minus, times, power | `7 ** 2` gives `49` |
| 2. Division | Three kinds | `1000 / 32`, `1000 // 32`, `1000 % 32` |
| 3. Order | Brackets first, then power, then times and divide, then plus and minus | `2 + 3 * 4` gives `14` |
| 4. Floats | A float is close, but often not exact | `0.1 + 0.2` |
| 5. Compare | Ask "close enough?" and not "exactly the same?" | `math.isclose(0.1 + 0.2, 0.3)` |
| 6. Fewer bits | AI models use 32, 16 and even fewer bits | `0.1` becomes `0.0999755859375` |

**The answer:** the computer writes numbers with zeros and ones. In this system, one tenth never ends, like 1/3 in our decimal system. So the computer has to round. The calculation is correct, but it starts with rounded numbers.

## 3. Three kinds of division

| Operator | Question | 1000 and 32 |
| --- | --- | --- |
| `/` | What is the exact result? Always a float. | `31.25` |
| `//` | How often does it fit? Rounded down. | `31` |
| `%` | What is left over? | `8` |

## 4. Compare floats

```python
import math

print(0.1 + 0.2 == 0.3)  # False
print(math.isclose(0.1 + 0.2, 0.3))  # True
```

Near zero, `isclose` also needs `abs_tol`, for example `math.isclose(x, 0, abs_tol=1e-9)`.

## 5. In AI: fewer bits

| Type | Memory for one number | How 0.1 is stored |
| --- | --- | --- |
| 64 bits, the Python float | 8 bytes | `0.1` (shown in its shortest form) |
| 32 bits | 4 bytes | `0.10000000149011612` |
| 16 bits | 2 bytes | `0.0999755859375` |

With 16 bits, `2048 + 1` gives `2048`. So small training steps can be lost. AI libraries use short floats for fast calculations and longer floats for sums. This is called mixed precision.

## 6. Common mistakes

| Mistake | Fix |
| --- | --- |
| `0.1 + 0.2 == 0.3` | `math.isclose(0.1 + 0.2, 0.3)` |
| `80 + 90 + 100 / 3` | `(80 + 90 + 100) / 3` |
| `rate = 0,5` gives two values | `rate = 0.5` |
| `round(2.5)` is `2`, not `3` | In the middle, Python goes to the even number |

## 7. Your turn

1. 50,000 images, 64 in one batch. How many full batches, and how many images are left?
2. Calculate the average of 80, 90 and 100.
3. Is `0.1 * 3` equal to `0.3`? Check it in two ways.

## 8. Check yourself

1. What does `17 % 5` give?
2. Why is `0.5 + 0.25` exact?
3. What is the type of `8 / 2`?

## Answers

**Tasks:** 1. `781` full batches, `16` images left. 2. `90.0`. 3. `False` with `==`, `True` with `isclose`.

**Check yourself:** 1. `2`. 2. One half and one quarter fit exactly into zeros and ones. 3. `float`, the result is `4.0`.

## Read more

- [Floating-point numbers in the Python tutorial](https://docs.python.org/3/tutorial/floatingpoint.html)
- [math.isclose](https://docs.python.org/3/library/math.html#math.isclose)
- [Mixed precision in PyTorch](https://docs.pytorch.org/docs/stable/amp.html)
