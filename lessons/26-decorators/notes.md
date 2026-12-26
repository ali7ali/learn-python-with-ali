## 1. The question

You want to know how long your functions take, without changing them. One line does it: `@timer`.

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. Wrap | A function around a function | `train = loud(train)` |
| 2. @ | The short form for the same thing | `@loud` |
| 3. Any call | All arguments, and the result | `*args, **kwargs` |
| 4. with | Something before and after a block | `with section("data"):` |
| 5. Your own | A generator with one `yield` | `@contextmanager` |
| 6. Cache | Remember results | `@cache` |

## 3. The pattern for a decorator

```python
import time
from functools import wraps


def timer(function):
    @wraps(function)  # keeps the name and the docstring
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = function(*args, **kwargs)
        seconds = time.perf_counter() - start
        print(f"{function.__name__}: {seconds:.1f} s")
        return result

    return wrapper
```

## 4. The pattern for a context manager

```python
from contextlib import contextmanager


@contextmanager
def section(name):
    print("open", name)  # before the block
    try:
        yield  # here runs the block
    finally:
        print("close", name)  # after it, also after an error
```

You learn more about `try` in the lesson about exceptions, in part 5.

## 5. In AI: no_grad, two ways

| For a block | For a function |
| --- | --- |
| `with no_grad():` | `@no_grad()` above the `def` |

Look at `no_grad.py`: a switch goes off before the block, and goes back to its old value after it. `torch.no_grad` saves memory, when you only want an answer from a model.

## 6. When is a cache right?

| Yes | No |
| --- | --- |
| The function is slow | It is already fast |
| Same input, same result | It uses luck, the time, or a file |
| The same input comes again | Every input is new, then it only eats memory |

The arguments must be hashable, like the keys of a dictionary. So a tuple works, and a list does not.

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| The wrapper loses the result | `return function(*args, **kwargs)` |
| `return wrapper()` | `return wrapper` |
| No `wraps` | `@wraps(function)` above the wrapper |
| No `finally` | `try`, `yield`, `finally` |

## 8. Your turn

1. `@count_calls`: count how often a function is called.
2. `with timer("sleep"):` measures a block.
3. `@remember`: your own small cache.

## 9. Check yourself

1. What does `@loud` above `def test():` mean, in the long form?
2. Which part of a context manager runs after an error?
3. Why does `fib(30)` need only 31 calls with a cache?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. `test = loud(test)`. 2. The part after `finally`. 3. It calculates each number from 0 to 30 only once.

## Read more

- [functools: wraps and cache](https://docs.python.org/3/library/functools.html)
- [contextlib](https://docs.python.org/3/library/contextlib.html)
- [torch.no_grad](https://docs.pytorch.org/docs/stable/generated/torch.no_grad.html)
