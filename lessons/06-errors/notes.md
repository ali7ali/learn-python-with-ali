## 1. The question

A program stops with six lines of red text, and one of the files is not even ours. Where do we begin?

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. Input | `input` always gives back a string | `input("How many images? ")` |
| 2. Convert | Convert the answer at once | `int(input("How many images? "))` |
| 3. Traceback | Read it from the bottom up | What, where, why |
| 4. Syntax error | Python can't read the file, and nothing runs | A missing bracket |
| 5. Runtime error | It stops in the middle | `45 / 0` |
| 6. Logic error | It runs, but the result is wrong | Missing brackets in an average |

## 3. Three questions for a traceback

```
Traceback (most recent call last):
  File "dice.py", line 7, in <module>
    print("Lucky number:", random.randint(low, high))
  File ".../random.py", line 341, in randint
    raise ValueError(f"empty range in randint({a}, {b})")
ValueError: empty range in randint(10, 1)
```

1. **What?** The last line: a `ValueError`, the range is empty.
2. **Where?** Go up to the first file that is yours: `dice.py`, line 7.
3. **Why?** The program asks for a number from 10 to 1. The small number must come first.

Other Python versions can show other words and another line number in `random.py`. The three questions stay the same.

## 4. Errors that you will meet often

| Name | Meaning |
| --- | --- |
| `SyntaxError` | The grammar is wrong |
| `IndentationError` | The spaces at the beginning of a line are wrong |
| `NameError` | Python does not know this name. Often a typing mistake. |
| `TypeError` | The wrong type, such as a string divided by an int |
| `ValueError` | The right type, but a wrong value, such as `int("ten")` |
| `ZeroDivisionError` | Divided by zero |
| `ModuleNotFoundError` | A library is not installed, or its name is wrong |

## 5. In AI

- A traceback from an AI library can have fifty lines. Ask the same three questions.
- Test everything with a very small amount of data, before you start a run of many hours.
- A model can train with a logic error, and no message appears. Always ask: can this result be true?

## 6. Common mistakes

| Mistake | Fix |
| --- | --- |
| Reading from the top | Begin with the last line |
| Calculating with `input` directly | `int(input(...))` |
| `int("0.5")` | `float("0.5")` |
| Five changes at once | One change, then run |

## 7. Your turn

1. Ask for a number of years, and print the days.
2. Run the program with the zero. Name the error and the line. Fix it.
3. Repair `average.py`.

## 8. Check yourself

1. Which kind of error stops the program before the first line runs?
2. `int("3.5")`: is it a `TypeError` or a `ValueError`?
3. Which kind of error shows no message?

## Answers

**Tasks:** 1. `print("Days:", years * 365)`. 2. `ZeroDivisionError`, the total must not be 0. 3. `(first + second) / 2`.

**Check yourself:** 1. A syntax error. 2. A `ValueError`. The type is right, but the value is not a whole number. 3. A logic error.

## Read more

- [Errors and exceptions in the Python tutorial](https://docs.python.org/3/tutorial/errors.html)
- [The list of built-in exceptions](https://docs.python.org/3/library/exceptions.html)
