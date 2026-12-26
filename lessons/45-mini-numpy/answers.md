# Lesson 45: answers

## Task 1: minus

First the test, in `tests/test_array.py`:

```python
def test_minus():
    a = Array([[5, 7], [9, 11]])
    assert a - a == a * 0
    assert a - 5 == Array([[0, 2], [4, 6]])
```

It fails. Then the method in `array.py`:

```python
def __sub__(self, other):
    return self.combine(other, lambda a, b: a - b)
```

## Task 2: sum and mean

```python
def sum(self):
    return sum(self.data)


def mean(self):
    return self.sum() / len(self.data)
```

Inside the method, `sum(...)` is still the function of Python. The method has the name `self.sum`.

## Task 3: a new shape

```python
def reshape(self, *shape):
    return Array.from_flat(self.data, shape)
```

The numbers stay in the same order, only the tuple is new. `Array([1, 2, 3, 4, 5, 6]).reshape(4, 2)` gives `ValueError: 6 numbers don't fit into the shape (4, 2)`.

## Task 4: why does 5 - a not work?

Python needs `__rsub__`. For plus, we could write `__radd__ = __add__`, because `5 + a` is the same as `a + 5`. But `5 - a` is not `a - 5`, so the order must be turned:

```python
def __rsub__(self, other):
    return self.combine(other, lambda a, b: b - a)
```
