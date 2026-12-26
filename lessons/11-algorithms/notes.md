## 1. The question

Which number, times itself, gives 2? We find it with three algorithms. They need 14,143 steps, 15 steps, and 3 steps.

## 2. The six steps

| Step | What we learn |
| --- | --- |
| 1. Question | A float is rounded, so we ask: is it close enough? This distance is the **tolerance**. |
| 2. Guess | Start at 0, and make tiny steps |
| 3. Bisection | Ask in the middle, and throw away the wrong half |
| 4. Code | Two ends, `low` and `high`, that move together |
| 5. Newton | Use the size of the mistake for the next guess |
| 6. Compare | A better idea is worth more than a faster computer |

## 3. Bisection

```python
low = 0.0
high = 2.0
while high - low > tolerance:
    middle = (low + high) / 2
    if middle * middle < x:
        low = middle  # too small: the answer is on the right
    else:
        high = middle  # too big: the answer is on the left
```

| Round | low | high | middle | middle times middle |
| --- | --- | --- | --- | --- |
| 1 | 0 | 2 | 1 | 1, too small |
| 2 | 1 | 2 | 1.5 | 2.25, too big |
| 3 | 1 | 1.5 | 1.25 | 1.5625, too small |
| 4 | 1.25 | 1.5 | 1.375 | 1.890625, too small |

Bisection only works if the answer is inside the range.

## 4. Newton's method for a square root

```python
guess = 1.0
while abs(guess * guess - x) > tolerance:
    guess = (guess + x / guess) / 2
```

If `guess` is too small, then `x / guess` is too big. The answer lies between them. The guesses are 1, then 1.5, then 1.41666..., then 1.4142156...

## 5. Compare

| Algorithm | Steps | Good | Not so good |
| --- | --- | --- | --- |
| Guess and check | 14,143 | Very simple | Slow |
| Bisection | 15 | Always works inside the right range | Needs a range |
| Newton | 3 | Very fast | Needs a formula, and a good first guess for harder problems |

## 6. In AI

Training has the same shape: guess, measure the mistake, make a small change, repeat. The AI course shows how it works with many numbers at the same time.

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| `while guess * guess != 2:` | Use a tolerance |
| The answer is outside the range | For a number bigger than 1, use 0 and the number. For a number between 0 and 1, use 0 and 1. |
| The wrong end moves | Too small: move `low`. Too big: move `high`. |
| `tolerance = 1e-20` | A float is not that exact. Use `1e-9`. |

## 8. Your turn

1. Find the square root of 10 with bisection.
2. How often can you cut 1,000,000 in half until 1 is left?
3. Start Newton with the guess 100. How many steps?

## Answers

1. Use `high = 10.0`. The result is about `3.162`.
2. 20 times.
3. 9 steps. Even a very bad guess is not a big problem here.

## Read more

- [math.sqrt](https://docs.python.org/3/library/math.html#math.sqrt), the function for daily use
- [Think Python, the chapter about iteration](https://allendowney.github.io/ThinkPython/), free to read online
