## 1. The question

One million square numbers: a list needs 8,448,728 bytes, and a generator about 200. The list keeps all the values. The generator only knows how to make the next one.

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. Next | Ask an iterator for one value | `next(words)` |
| 2. Loop | `for` uses `iter` and `next` inside | `for word in words:` |
| 3. Yield | Give one value, and take a break | `yield n` |
| 4. Lazy | Nothing happens before you ask, and only once | `sum(numbers)` |
| 5. Pipeline | One generator feeds the next | `(line.strip() for line in lines)` |
| 6. Endless | Take only what you need | `islice(numbers, 5)` |

## 3. return and yield

| `return` | `yield` |
| --- | --- |
| The function is finished | The function takes a break |
| One result | Many values, one after the other |
| Forgets its names | Remembers its names |

```python
def countdown(n):
    while n > 0:
        yield n
        n -= 1


print(list(countdown(3)))  # [3, 2, 1]
```

## 4. Square or round brackets?

| Code | You get |
| --- | --- |
| `[n * n for n in range(5)]` | A list, with all values now |
| `(n * n for n in range(5))` | A generator, with one value at a time |

In numbers, you can write an underscore to read them better: `1_000_000` is one million.

## 5. In AI: a stream of batches

```python
def tokens(texts):
    for text in texts:
        yield from text.split()


def batches(items, size):
    batch = []
    for item in items:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:  # the last one, maybe not full
        yield batch
```

`yield from` gives back all values of a list, one after the other.

## 6. Good to know: itertools

| Tool | What it does |
| --- | --- |
| `islice(items, 5)` | The first five values |
| `chain(a, b)` | First all of a, then all of b |
| `batched(items, 4)` | Groups of four, as tuples (Python 3.12 or newer) |

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| Using a generator two times | Make a list, or a new generator |
| `len(generator)` | `sum(1 for _ in generator)`, but then it is empty |
| `print(countdown(3))` | `print(list(countdown(3)))` |
| `list(even_numbers())` without an end | `list(islice(even_numbers(), 5))` |

## 8. Your turn

1. A generator for square numbers.
2. Repeat a list without end.
3. All windows of a list: `["the", "cat"]`, `["cat", "sat"]`, and so on.

## 9. Check yourself

1. When does the code in a generator function start?
2. `g = (n for n in [1, 2])`. What does `list(g)` give the first time, and the second time?
3. When is a list better than a generator?

## Answers

**Tasks:** see `answers.py`. In task 2: `while True: yield from items`.

**Check yourself:** 1. With the first `next`, for example in a `for` loop. 2. `[1, 2]`, and then `[]`. 3. When the data is small, or when you need it several times, or with an index.

## Read more

- [Generators in the Python tutorial](https://docs.python.org/3/tutorial/classes.html#generators)
- [itertools](https://docs.python.org/3/library/itertools.html)
