## 1. The question

The program saves the best weights. Why are they wrong at the end?

```python
if loss < best_loss:
    best_loss = loss
    best = weights  # no copy, only a second name
```

The training changes `weights`, and `best` is the same list. The repair is `best = weights.copy()`.

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. Share | `=` gives a name to a thing. It never makes a copy. | `best = weights` |
| 2. is | `==` compares the values, `is` asks for the same object. | `a is b` |
| 3. Copy | Make a second list. | `weights.copy()` or `weights[:]` |
| 4. Inside | A copy is only one level deep (**shallow copy**). | `layers.copy()` |
| 5. Deep | Copy everything inside, too (**deep copy**). | `copy.deepcopy(layers)` |
| 6. Safe | Things that can't change are safe to share. | numbers, strings |

Two names for one object have a name in books: **aliasing**.

## 3. Three choices

| You write | You get | Change the outer list | Change an inner list |
| --- | --- | --- | --- |
| `b = a` | One more name | Both see it | Both see it |
| `b = a.copy()` | A new outer list | Only one sees it | Both see it |
| `b = copy.deepcopy(a)` | Everything new | Only one sees it | Only one sees it |

A deep copy needs more time and memory. Use it when there are lists inside your list.

## 4. Mutable and immutable

| Can change (mutable) | Can't change (immutable) |
| --- | --- |
| list, dictionary, set | int, float, str, bool, None, tuple |

`x = x + 1` does not change the number. Python makes a new number, and moves the name `x` to it.

## 5. In AI

```python
array = np.array([1, 2, 3, 4])
part = array[:2]  # a view: the same memory
part[0] = 99
print(array)  # [99  2  3  4]
```

- The slice of a list is a copy. The slice of a NumPy array is a **view**. Use `array[:2].copy()` when you need a copy.
- In PyTorch, `model.state_dict()` is not a copy of the weights. Save the best model with `copy.deepcopy(model.state_dict())`, or write it to a file.

## 6. Common mistakes

| Mistake | Fix |
| --- | --- |
| `best = weights` | `best = weights.copy()` |
| `layers.copy()` with lists inside | `copy.deepcopy(layers)` |
| `[[0, 0, 0]] * 2` repeats the same row | Make each row on its own, or in a loop |
| `if name is other:` | `if name == other:` |

Use `is` for `None`: `if best is None:`.

## 7. Your turn

1. Make a second list with one value more. The first list stays as it is.
2. Build a table with two rows that are really separate.
3. Save nested settings before an experiment changes them.

## 8. Check yourself

1. `a = [1]`, `b = a`, `b.append(2)`. What is `a`?
2. `a = [1, 2]`, `b = [1, 2]`. What is `a == b`, and what is `a is b`?
3. When is `copy()` not enough?

## Answers

**Tasks:** 1. `second = first.copy()`, then `second.append(4)`. 2. Add a new `[0, 0, 0]` in every round of a loop. 3. `backup = copy.deepcopy(layers)`.

**Check yourself:** 1. `[1, 2]`. 2. `True` and `False`. 3. When there are lists inside the list.

## Read more

- [copy in the Python library](https://docs.python.org/3/library/copy.html)
- [Copies and views in NumPy](https://numpy.org/doc/stable/user/basics.copies.html)
- [Saving and loading models in PyTorch](https://docs.pytorch.org/tutorials/beginner/saving_loading_models.html)
