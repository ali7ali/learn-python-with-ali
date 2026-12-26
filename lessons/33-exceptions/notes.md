## 1. The question

A program runs for three days. One bad line comes, and everything stops. How does a program survive an error? It catches the errors that you expect, and only those.

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. try | Try it, and have a plan B | `try:` and `except ValueError:` |
| 2. The right one | Which error do I expect? | `KeyError`, `FileNotFoundError` |
| 3. Two errors | Two different answers | `except ValueError as error:` |
| 4. raise | Your own error | `raise ValueError("...")` |
| 5. else, finally | What runs when? | see below |
| 6. Hidden bugs | Never catch everything | not `except:` alone |

## 3. What runs when?

| Part | No error | The error that you expect | Another error |
| --- | --- | --- | --- |
| `try` | all of it | until the error | until the error |
| `except` | no | yes | no |
| `else` | yes | no | no |
| `finally` | yes | yes | yes, then the program stops |

## 4. Errors that you will meet

| Name | Reason |
| --- | --- |
| `ValueError` | The right type, but a wrong value: `float("n/a")` |
| `TypeError` | The wrong type: `"3" + 1` |
| `KeyError` | The key is not in the dictionary |
| `IndexError` | The position is not in the list |
| `FileNotFoundError` | The file is not there |
| `ZeroDivisionError` | Division by zero |
| `json.JSONDecodeError` | Broken JSON |
| `ConnectionError` | A problem with the network |

## 5. Catch it, or let it crash?

| Catch it | Let it crash |
| --- | --- |
| You have a good plan B | You only want to hide the red text |
| The data comes from outside | It is a bug in your own code |
| You count it, or write it down | Nobody would notice it |

## 6. In AI: a run that doesn't give up

`long_run.py` reads JSON Lines. It skips broken lines, but it saves their numbers. If more than half of the lines are bad, it stops with a clear error. Then something bigger is wrong.

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| `except:` without a name | `except ValueError:` |
| `pass` in the plan B | Count it, or write it down |
| 50 lines under `try` | Only the line that can go wrong |
| `raise ValueError` without a text | Say what you expected, and what you got |

## 8. Your turn

1. An average that returns `None` for an empty list.
2. Check a learning rate, and raise a clear error.
3. Try again, if a server doesn't answer.

## 9. Check yourself

1. When does the part after `else` run?
2. Why is `except:` without a name dangerous?
3. When is it good to raise your own error?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. Only if there was no error in `try`. 2. It also catches your typing mistakes, and hides them. 3. When a value makes no sense, as early as possible.

## Read more

- [Python tutorial: errors and exceptions](https://docs.python.org/3/tutorial/errors.html)
- [All built-in exceptions](https://docs.python.org/3/library/exceptions.html)
