## 1. The question

```python
step = 0


def next_step():
    step = step + 1
    return step
```

Why does this stop with an `UnboundLocalError`? Because of the `=`, `step` is a local name in the whole function. And it has no value yet.

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. Inside | Names in a function are local | `result = x * x` |
| 2. Look up | Four places, in a fixed order | see section 3 |
| 3. Assign | `=` makes a new local name | `rate = 0.5` |
| 4. In, out | Better than `global` | `step = next_step(step)` |
| 5. Remember | A closure keeps values | `double = make_scaler(2)` |
| 6. Count | `nonlocal` changes them | `nonlocal count` |

## 3. Where Python looks: LEGB

| Letter | Place |
| --- | --- |
| L, local | In this function |
| E, enclosing | In the function around it |
| G, global | In the file |
| B, built-in | Names of Python, like `print` and `len` |

Python takes the first one that it finds. So `sum = 5` hides the function `sum`.

## 4. A closure

```python
def make_scaler(factor):
    def scale(x):
        return x * factor

    return scale  # without brackets: the function itself


double = make_scaler(2)
print(double(10))  # 20
```

## 5. A counter

```python
def make_counter():
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count

    return counter
```

Every counter has its own memory, and nobody outside changes it by accident.

## 6. In AI: warmup

```python
def make_warmup(steps):
    def factor(step):
        if step < steps:
            return (step + 1) / steps
        return 1.0

    return factor


warmup = make_warmup(4)
print([warmup(step) for step in range(6)])
# [0.25, 0.5, 0.75, 1.0, 1.0, 1.0]
```

In PyTorch, you can give such a function to `LambdaLR`. It multiplies the learning rate with the factor.

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| Using a local name outside | `result = square(4)` |
| `sum = 5`, `list = [1, 2]` | Another name: `total`, `numbers` |
| `return scale()` | `return scale` |
| `global` for everything | Values in, values out |

## 8. Your turn

1. `make_greeter("Hello")` makes a function that greets.
2. A counter with a start value.
3. A running average that remembers all values.

## 9. Check yourself

1. `x = 1`, and in a function `x = 2`. What is `x` outside after the call?
2. When do you need `nonlocal`?
3. Do two counters share their number?

## Answers

**Tasks:** see `answers.py`. In task 3, you need no `nonlocal`, because `values.append(...)` changes the list, and does not use `=`.

**Check yourself:** 1. `1`. 2. When the inner function changes a name of the outer function with `=`. 3. No.

## Read more

- [Python scopes](https://docs.python.org/3/tutorial/classes.html#python-scopes-and-namespaces)
- [Why do I get an UnboundLocalError?](https://docs.python.org/3/faq/programming.html#why-am-i-getting-an-unboundlocalerror-when-the-variable-has-a-value)
