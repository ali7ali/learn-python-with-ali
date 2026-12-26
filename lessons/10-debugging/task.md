# Lesson 10: tasks

Try first. The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Trace `exercise.py` by hand. It should print 6, but it prints 3. | Make a table with `number` and `total`. | The first wrong place |
| 2. Check your idea with the debugger in VS Code, and fix the bug. | F9 in the line `total += number`, then F5 and F10. | `1 + 2 + 3 = 6` |
| 3. A program counts the letter `a` with `if letter == "a":`. For `"Anna has a cat"` it misses one. What is the smallest text that shows the bug? How do you fix it? | Try a text with one letter. | The text `"A"`, and `lower()` |

## Harder, optional

4. Run `accuracy_stop.py`. Use only `n` and `p correct`, and go through two rounds.
5. Take one of your own older programs. Set a breakpoint, and look at the variables while it runs.
