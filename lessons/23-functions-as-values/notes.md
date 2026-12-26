## 1. The question

Model A is always a little wrong. Model B is perfect three times, and once far away. Which one is better? It depends on the function that you use to judge.

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. Value | Without brackets, we mean the function itself | `f = relu` |
| 2. Pass | Give a function to a function | `apply(relu, numbers)` |
| 3. Lambda | A small function without a name | `lambda x: x + 1` |
| 4. Key | Tell `sorted`, `min` and `max` what to look at | `key=len` |
| 5. Map | Know `map` and `filter` | `list(map(str.lower, words))` |
| 6. Partial | Fill in some arguments | `partial(round, ndigits=2)` |

## 3. Sort with a key

```python
models = [("small", 0.42), ("large", 0.19), ("medium", 0.27)]
print(sorted(models, key=lambda model: model[1]))
print(min(models, key=lambda model: model[1]))  # ('large', 0.19)

votes = {"cat": 3, "dog": 7, "bird": 2}
print(max(votes, key=votes.get))  # dog
```

`sorted(..., reverse=True)` puts the largest value first.

## 4. Which form?

| You want | Take |
| --- | --- |
| Something small, only once | `lambda` |
| A name, or more than one line | `def` |
| Change or filter a list | A comprehension |
| A function that already exists, for every value | `map` |

## 5. In AI: one function changes the winner

```python
def mean_loss(errors, loss):
    return sum(loss(error) for error in errors) / len(errors)
```

| Loss | Model A | Model B | Winner |
| --- | --- | --- | --- |
| absolute | 1.0 | 0.75 | B |
| squared | 1.0 | 2.25 | A |

The averages have names: mean absolute error (MAE), and mean squared error (MSE).

## 6. Good to know: the trap in a loop

```python
functions = [lambda x: x * n for n in [1, 2, 3]]
print([f(10) for f in functions])  # [30, 30, 30]

functions = [lambda x, n=n: x * n for n in [1, 2, 3]]
print([f(10) for f in functions])  # [10, 20, 30]
```

The first version looks up `n` only when you call the function. Then the loop is over, and `n` is 3.

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| `apply(relu(), numbers)` | `apply(relu, numbers)` |
| `sorted(words, key=len(words))` | `sorted(words, key=len)` |
| `double = lambda x: x * 2` | `def double(x): return x * 2` |
| A lambda in a loop | `lambda x, n=n: x * n` |

## 8. Your turn

1. Sort words by their length.
2. Find the word with the highest chance: `{"mat": 0.61, "dog": 0.08, "moon": 0.31}`.
3. `run_all(text, functions)` sends a text through a list of functions.

## 9. Check yourself

1. What does `sorted([-3, 1, 2], key=abs)` give?
2. What is the difference between `key=len` and `key=len()`?
3. What does `(lambda a, b: a + b)(2, 3)` give?

## Answers

**Tasks:** 1. `sorted(words, key=len)`. 2. `max(chances, key=chances.get)`. 3. `for function in functions: text = function(text)`.

**Check yourself:** 1. `[1, 2, -3]`. 2. `len` is the function. `len()` calls it, and gives an error. 3. `5`.

## Read more

- [Sorting techniques](https://docs.python.org/3/howto/sorting.html)
- [functools.partial](https://docs.python.org/3/library/functools.html#functools.partial)
