# Lesson 33: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. `average(numbers)` returns `None` for an empty list. | Let it crash first. The last line shows you the name of the error. | `3.0 None` |
| 2. `set_lr(lr)` raises a `ValueError`, if the learning rate is not between 0 and 1. | `if not 0 < lr <= 1:` and an f-string for the message. | `the learning rate must be between 0 and 1, not -1` |
| 3. `retry(function, attempts=3)` calls a function again, if there is a `ConnectionError`. | A loop, and `return` in the `try` part. In the last round, use `raise` alone: it raises the same error again. | `attempt 1: no answer`, `attempt 2: no answer`, `hello` |

## Harder, optional

4. Add a break before the next attempt in task 3: 1 second, then 2, then 4. Why is this friendlier to the server?
5. Change `long_run.py`, so that it writes the bad lines into a file.
