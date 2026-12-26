## 1. The question

The program prints `Accuracy: 0.2`. We counted 4 correct answers of 5, so it should be `0.8`. There is no error message. How do we find the bug without guessing?

## 2. Six tools

| Tool | What to do |
| --- | --- |
| 1. Expect | Write down what should come out, and what really comes out |
| 2. Trace | Play computer on paper, and find the first wrong value |
| 3. Print | Show the names and values inside the loop |
| 4. Pause | Write `breakpoint()`, and look around in the terminal |
| 5. VS Code | Set a red dot, and go through the program line by line |
| 6. Shrink | Make the input as small as possible, while the bug is still there |

**The answer:** `correct = 1` must be `correct += 1`.

## 3. The trace

| Round | answer | guess | correct is | should be |
| --- | --- | --- | --- | --- |
| 1 | 1 | 1 | 1 | 1 |
| 2 | 0 | 0 | 1 | **2** |
| 3 | 1 | 0 | 1 | 2 |
| 4 | 1 | 1 | 1 | 3 |
| 5 | 0 | 0 | 1 | 4 |

The first wrong value is in round 2. Look for the mistake there.

## 4. The debugger in the terminal

Write `breakpoint()` in the line where the program should stop, and run it.

| Command | What it does |
| --- | --- |
| `p correct` | Prints the value of a name |
| `n` | Goes one line further |
| `c` | Continues until the next breakpoint |
| `q` | Quits. Since Python 3.14, it asks if you are sure. |

## 5. The debugger in VS Code

| Key | What it does |
| --- | --- |
| F9, or a click left of the line number | Sets or removes a breakpoint |
| F5 | Starts the debugger, or continues |
| F10 | Goes one line further |
| Shift + F5 | Stops |

The part **Variables** on the left shows every name with its value. On some laptops, you have to press Fn at the same time.

## 6. A useful print

```python
print(f"{answer=} {guess=} {correct=}")
```

## 7. Common mistakes

| Mistake | Better |
| --- | --- |
| Changing something and hoping | Find the first wrong value first |
| Reading what you wanted to write | Explain each line out loud |
| Three changes, one run | One change, one run |
| `breakpoint()` stays in the code | Remove it before you share the program |

## 8. Your turn

1. Trace `exercise.py` by hand.
2. Check it with the debugger, and fix it.
3. Find the smallest text that shows the bug with the letter `a`.

## Answers

1. In round 1, `total` is 1. In round 2, it is 3. Round 3 is missing, because `range(1, 3)` stops before 3.
2. `range(1, 4)`.
3. The text `"A"`. Use `lower()` before you compare.

## Read more

- [Python debugging in VS Code](https://code.visualstudio.com/docs/python/debugging)
- [pdb, the Python debugger](https://docs.python.org/3/library/pdb.html)
