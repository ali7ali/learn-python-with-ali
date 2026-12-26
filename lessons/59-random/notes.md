## 1. The question

23 people are in a room. How likely is it that two of them have the same birthday? You could use a formula. Or you let the computer play it 100,000 times.

## 2. The six steps

| Step | What we learn |
| --- | --- |
| 1. Seed | The same random numbers again |
| 2. Choose | One of several things, also with different chances |
| 3. Shuffle | A mixed order, but keep the pairs |
| 4. Normal | Most numbers are in the middle |
| 5. Play | Simulate something many times |
| 6. How sure? | More tries, a better answer |

## 3. The generator

```python
import numpy as np

rng = np.random.default_rng(42)
print(rng.integers(1, 7, size=5))  # five dice: [1 5 4 3 3]
```

Make **one** generator at the top of your program, and use it everywhere. In old code, you see `np.random.seed(42)` and `np.random.rand()`. They still work, but use `default_rng` for new code.

| Code | Result |
| --- | --- |
| `rng.random(3)` | Numbers from 0 to 1 |
| `rng.integers(1, 7, size=5)` | 1 to 6, the 7 is not included |
| `rng.choice(names, size=4)` | Four names, one can come twice |
| `rng.permutation(4)` | 0 to 3 in a mixed order |
| `rng.normal(170, 10, size=100)` | Around 170, spread 10 |

## 4. Shuffle, but keep the pairs

```python
order = rng.permutation(len(texts))
texts, labels = texts[order], labels[order]
```

One order for both. If you shuffle them separately, the cat becomes a bus.

## 5. The birthdays

```python
days = rng.integers(0, 365, size=(100_000, 23))
days.sort(axis=1)
found = (days[:, 1:] == days[:, :-1]).any(axis=1)
print(found.mean())  # about 0.51
```

Sort each room. If two people have the same day, they are now neighbors.

## 6. How sure can we be?

| Throws of a coin | Results of 20 experiments |
| --- | --- |
| 100 | 40 % to 68 % |
| 10,000 | 49.0 % to 51.0 % |
| 1,000,000 | 49.9 % to 50.1 % |

For 10 times more precision, you need 100 times more tries.

**In AI:** a chat model gives every word a chance, and then `rng.choice(words, p=p)` takes one. With a low temperature, the best word wins almost always. With a high one, you get more surprises.

## 7. Common mistakes

| Mistake | Better |
| --- | --- |
| No seed in an experiment | `default_rng(42)` |
| A new generator inside the loop | One generator, at the top |
| Shuffle texts and labels separately | One order for both |
| Too few tries | 100,000, not 100 |

## 8. Your turn

1. Two dice: how likely is a 7?
2. Split data: 80 % for training, 20 % for the test.
3. Find pi with random points.

## 9. Check yourself

1. Two programs use the seed 42. Do they get the same numbers?
2. What is wrong with `for i in range(5): print(np.random.default_rng(1).random())`?
3. You want half of the error. How many more tries do you need?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. Yes, if they call the same methods in the same order, with the same version of NumPy. 2. It prints the same number five times. 3. Four times as many.

## Read more

- [NumPy: random generator](https://numpy.org/doc/stable/reference/random/generator.html)
