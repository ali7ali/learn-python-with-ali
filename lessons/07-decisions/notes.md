## 1. The question

A model is training. The loss goes down, and then it goes up again. How can the program decide on its own if it should continue or stop?

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. Compare | The answer is `True` or `False` | `loss < best_loss` |
| 2. if | Run a block only when it is true | `if loss < best_loss:` |
| 3. elif | More than two ways. The first match wins. | `elif accuracy >= 0.5:` |
| 4. and, or, not | Combine questions | `if a >= 3 or b:` |
| 5. Truth | Zero, empty and `None` count as false | `if not name:` |
| 6. match | One value, a few fixed cases | `case "train":` |

**The answer:**

```python
if loss < best_loss:
    print("Better: save the model and continue")
elif epochs_without_progress >= 3:
    print("Stop: no progress for a long time")
else:
    print("Not better, but try again")
```

This is called early stopping.

## 3. Comparisons

| Sign | Question |
| --- | --- |
| `==` | Is it equal? |
| `!=` | Is it different? |
| `<` and `>` | Is it smaller, or bigger? |
| `<=` and `>=` | Is it smaller or equal, or bigger or equal? |
| `0 < loss < 1` | Is it between the two? |

## 4. Which values count as true?

| Counts as false | Counts as true |
| --- | --- |
| `0`, `0.0`, `""`, `None`, `False`, and later also empty lists and dictionaries | Almost everything else, also `"0"`, `"no"`, `" "` and `-5` |

## 5. match

```python
match command:
    case "train":
        print("Training starts")
    case "test" | "check":
        print("Testing starts")
    case _:
        print("Unknown command")
```

`|` means or. `_` means everything else.

## 6. Common mistakes

| Mistake | Fix |
| --- | --- |
| `if mode = "train":` | `if mode == "train":` |
| `if loss < 0.5` without a colon | `if loss < 0.5:` |
| No spaces after the `if` line | Four spaces |
| `if mode == "a" or "b":` is always true | `if mode == "a" or mode == "b":` |
| The easy condition comes first | Put the hardest condition first |

## 7. Your turn

1. Print if a number is even or odd.
2. Repair the order, so that `0.95` is `excellent`.
3. Check that a batch size is bigger than 0, and that it can be divided by 8.

## 8. Check yourself

1. What does `bool("False")` give?
2. `loss = 0.31` and `best_loss = 0.31`. Is `loss < best_loss` true?
3. How many blocks of an `if`, `elif`, `else` run?

## Answers

**Tasks:** 1. `if number % 2 == 0:`. 2. First `>= 0.9`, then `>= 0.5`. 3. `if batch_size > 0 and batch_size % 8 == 0:`.

**Check yourself:** 1. `True`, the string is not empty. 2. No, they are equal. 3. Exactly one.

## Read more

- [More control flow tools in the Python tutorial](https://docs.python.org/3/tutorial/controlflow.html)
- [Truth value testing](https://docs.python.org/3/library/stdtypes.html#truth-value-testing)
