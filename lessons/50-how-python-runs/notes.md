## 1. The question

Ten million numbers, the same sum, three times: 268 ms with a loop, 82 ms with `sum`, and 5.5 ms with NumPy. Why?

## 2. The six steps

| Step | What we learn |
| --- | --- |
| 1. Bytecode | Python translates your code into small instructions |
| 2. Machine | The interpreter runs them, one after the other |
| 3. Objects | Even the number 1 needs 28 bytes |
| 4. Counting | No name left, memory free |
| 5. Circles | The garbage collector finds objects that hold each other |
| 6. Speed | Why loops are slow, and compiled code is fast |

## 3. Look at the bytecode

```python
import dis


def add(a, b):
    return a + b


dis.dis(add)
```

In Python 3.14, you see: take `a` and `b`, add them, return the result. The names change with every version.

## 4. When is an object freed?

| Code | Names that point to the object |
| --- | --- |
| `a = Model("first")` | 1 |
| `b = a` | 2 |
| `del a` | 1 |
| `b = None` | 0: freed at once |

`del` deletes a name, not an object.

## 5. Why are loops slow?

| Python loop, for each number | NumPy, for the whole array |
| --- | --- |
| Read some instructions | Compiled code, no bytecode in the loop |
| Go to the address of the object | The numbers stand side by side |
| Check the types | The type is checked once |
| Make a new object for the result | Several numbers in one step |

## 6. In AI: few and big orders

| One million numbers | Time |
| --- | --- |
| 1,000,000 orders with 1 number | 672 ms |
| 10,000 orders with 100 numbers | 9.2 ms |
| 100 orders with 10,000 numbers | 1.1 ms |

Python is the boss, and fast code does the work. Every order has a price. That's why AI code works with batches and big tables.

## 7. Common mistakes

| Mistake | Better |
| --- | --- |
| "Python is too slow for AI" | Python gives the orders, compiled code calculates |
| A Python loop over a NumPy array | `array.sum()` |
| "`del` frees the memory" | Only if no other name is left |
| `sys.getsizeof` for a whole list | It counts only the list. See lesson 51 |

## 8. Your turn

1. Compare the bytecode of two functions.
2. Measure a list and an array with 1,000 numbers.
3. Guess which object is freed first.

## 9. Check yourself

1. What is in the folder `__pycache__`?
2. A model has two names. You delete one of them. Is the memory free?
3. Why is `sum(numbers)` faster than your own loop?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. The bytecode of modules that you imported. 2. No. The other name still points to it. 3. Its loop is written in C, so there is no bytecode for each number.

## Read more

- [dis](https://docs.python.org/3/library/dis.html)
- [gc](https://docs.python.org/3/library/gc.html)
