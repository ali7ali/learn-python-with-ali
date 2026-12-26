## 1. The question

You write `a + b`, `len(a)` or `model(x)`. How does Python know what that means for your own type? It looks for methods with special names.

## 2. The six steps

| Step | You write | Python calls |
| --- | --- | --- |
| 1. repr | `print(a)` | `a.__repr__()` |
| 2. Plus | `a + b` | `a.__add__(b)` |
| 3. Equal | `a == b` | `a.__eq__(b)` |
| 4. len and [ ] | `len(a)`, `a[0]` | `a.__len__()`, `a.__getitem__(0)` |
| 5. Loops | `for x in a` | `a[0]`, `a[1]`, ... until `IndexError` |
| 6. Call | `double(a)` | `double.__call__(a)` |

## 3. The most important lines

```python
class Vector:
    def __init__(self, values):
        self.values = list(values)

    def __repr__(self):
        return f"Vector({self.values})"

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        pairs = zip(self.values, other.values, strict=True)
        return Vector(a + b for a, b in pairs)
```

## 4. More special methods

| You write | Method |
| --- | --- |
| `a - b`, `a * b`, `a @ b` | `__sub__`, `__mul__`, `__matmul__` |
| `3 * a`, when the left side doesn't know what to do | `__rmul__` |
| `a < b` | `__lt__` |
| `a[0] = 5` | `__setitem__` |
| `x in a` | `__contains__`, or a loop |
| `str(a)`, a text for users | `__str__`, or else `__repr__` |
| `for x in a` | `__iter__`, if it exists |
| `with a:` | `__enter__`, `__exit__` |

If a class has `__eq__`, its objects can't be keys of a dictionary anymore, unless you also write `__hash__`. That is good for objects that can change.

## 5. In AI

A PyTorch dataset has `__len__` and `__getitem__`. The data loader needs nothing else. A model has `__call__`: it does some work of its own, and then it calls your method `forward`. So write `model(x)`, and not `model.forward(x)`.

## 6. Common mistakes

| Mistake | Fix |
| --- | --- |
| `__repr__` prints | It returns a string |
| `__add__` changes the left side | Return a new object |
| `a.__len__()` | `len(a)` |
| `+` with a strange meaning | A normal method with a clear name |

## 7. Your turn

1. A clear text for the model from lesson 40.
2. A vector times a number, from both sides.
3. A pipeline: many steps in one call.

## 8. Check yourself

1. Why does `for x in a` work, if you only wrote `__getitem__`?
2. What is the difference between `is` and `==`?
3. What does `return NotImplemented` do?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. Python asks for item 0, 1, 2 and so on, until there is an `IndexError`. 2. `is` asks for the same object, `==` for the same values. 3. It tells Python that this method can't do it. Python then tries the other side, and at the end it raises a `TypeError`.

## Read more

- [All special method names](https://docs.python.org/3/reference/datamodel.html#special-method-names)
- [PyTorch: datasets and data loaders](https://docs.pytorch.org/tutorials/beginner/basics/data_tutorial.html)
