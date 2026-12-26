## 1. The question

A model has parts, and the parts have parts. How many numbers does it have? A loop only sees one level. A function that calls itself sees all of them.

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. Base | The case that stops | `if n == 0:` |
| 2. Smaller | Solve a smaller problem first | `numbers[0] + total(numbers[1:])` |
| 3. Stack | The calls wait on top of each other | the last one is finished first |
| 4. Nested | Lists inside lists | `flatten([1, [2, [3]]])` |
| 5. Tree | A loop for the parts, recursion for the depth | `count(model)` |
| 6. Limit | About 1000 calls | `RecursionError` |

## 3. What happens in total([2, 3, 4])

| Call | Waits for | Then |
| --- | --- | --- |
| `total([2, 3, 4])` | 2 + ? | 2 + 7 = 9 |
| `total([3, 4])` | 3 + ? | 3 + 4 = 7 |
| `total([4])` | 4 + ? | 4 + 0 = 4 |
| `total([])` | nothing | 0 |

Read the second column down, and the third column up.

## 4. Count a model

```python
block = {"attention": 40, "mlp": 80}
model = {"embedding": 50, "block": block, "head": 50}


def count(part):
    if not isinstance(part, dict):
        return part
    return sum(count(p) for p in part.values())


print(count(model))  # 220
```

`isinstance(value, dict)` asks: is this value a dictionary?

## 5. In AI: a formula is a tree

```python
def evaluate(node):
    if not isinstance(node, tuple):
        return node
    sign, left, right = node
    a = evaluate(left)
    b = evaluate(right)
    return a + b if sign == "+" else a * b


print(evaluate(("+", ("*", 3, 4), 2)))  # 14
```

AI libraries keep such a graph of your calculation. In the training, they walk back through it.

## 6. Loop or recursion?

| Take a loop | Take recursion |
| --- | --- |
| A flat list | Folders, trees, nested data |
| Many thousand steps | A few levels |
| It has to be fast | It has to be easy to read |

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| No base case | Write it first |
| `countdown(n)` | `countdown(n - 1)` |
| `total(numbers[1:])` without `return` | `return numbers[0] + total(numbers[1:])` |
| Recursion for a flat list | `sum(numbers)` |

## 8. Your turn

1. The factorial: `factorial(5)` is 120.
2. How deep is a nested list?
3. All file names in a tree of folders.

## 9. Check yourself

1. Which two parts does every recursive function need?
2. What does `count(7)` give in section 4?
3. What happens without a base case?

## Answers

**Tasks:** 1. `if n == 0: return 1`, then `return n * factorial(n - 1)`. 2. and 3. see `answers.py`.

**Check yourself:** 1. A base case, and a step to a smaller problem. 2. `7`, because it is a leaf. 3. A `RecursionError`.

## Read more

- [isinstance](https://docs.python.org/3/library/functions.html#isinstance)
- [Think Python, chapter 5](https://allendowney.github.io/ThinkPython/chap05.html): conditionals and recursion, free to read
