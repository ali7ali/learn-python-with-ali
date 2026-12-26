## 1. The question

What do the numbers in `(32, 3, 224, 224)` mean, and how do we give them good names?

```python
batch, channels, height, width = images.shape
```

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. Record | A few parts that belong together and never change | `result = ("adam", 0.31, 12)` |
| 2. Unpack | One name for each value | `name, loss, epoch = result` |
| 3. Swap | Two values change places | `low, high = high, low` |
| 4. Star | The rest, always as a list | `first, *middle, last = losses` |
| 5. Loop | Unpack in every round | `for loss, name in results:` |
| 6. Two results | One tuple comes back, and you unpack it | `batches, left = divmod(1000, 32)` |

## 3. List or tuple?

| List | Tuple |
| --- | --- |
| `[0.9, 0.5, 0.3]` | `("adam", 0.31, 12)` |
| Many things of the same kind | One thing with a few parts |
| Can change (mutable) | Can't change (immutable) |

The comma makes the tuple, not the brackets: `(5)` is the number 5, and `(5,)` is a tuple with one value. An empty tuple is `()`.

## 4. Why the swap works

```python
low, high = high, low
```

Python first looks at the whole right side, and makes a tuple with both values. Then it gives them to the names on the left.

## 5. Find the best record

```python
results = [(0.42, "sgd"), (0.31, "adam"), (0.55, "none")]
print(min(results))  # (0.31, 'adam')
```

Tuples are compared from left to right. If the first values are equal, the second values decide.

## 6. In AI: shapes

| Shape | Meaning |
| --- | --- |
| `(32, 3, 224, 224)` | 32 images, 3 colors, 224 x 224 pixels |
| `(8, 512)` | 8 texts with 512 tokens each |
| `(1000,)` | A vector with 1000 numbers |

When something is broken, print the shape first.

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| `a, b = (1, 2, 3)`: too many values to unpack | `a, b, c = (1, 2, 3)` |
| `shape = (5)` | `shape = (5,)` |
| `lr = 0.001,` is suddenly a tuple | `lr = 0.001` |
| `a = b` and then `b = a` | `a, b = b, a` |

## 8. Your turn

1. Unpack `date = (2027, 1, 15)`, and print `15.1.2027`.
2. Take the first token of `["<start>", "I", "like", "cats"]`, and then all the others.
3. How many minutes and seconds are 500 seconds?

## 9. Check yourself

1. What is the type of `(7,)`, and what is the type of `(7)`?
2. `a, *b = [1, 2, 3]`. What is `b`?
3. Which one is smaller: `(1, 9)` or `(2, 0)`?

## Answers

**Tasks:** 1. `year, month, day = date`. 2. `start, *tokens = ...`. 3. 8 minutes and 20 seconds.

**Check yourself:** 1. A tuple, and an int. 2. `[2, 3]`. 3. `(1, 9)`, because 1 is smaller than 2.

## Read more

- [Tuples in the Python tutorial](https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences)
- [divmod](https://docs.python.org/3/library/functions.html#divmod)
