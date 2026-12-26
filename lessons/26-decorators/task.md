# Lesson 26: tasks

Start with the two patterns from the study notes. The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. `@count_calls` prints the number of the call, every time. | `count = 0` outside of the wrapper, and `nonlocal count` inside. | `predict: call 1`, `predict: call 2` |
| 2. `with timer("sleep"):` prints how long the block takes. | `@contextmanager`, and look at the clock before and after `yield`. | `sleep: 0.3 s` for `time.sleep(0.3)` |
| 3. `@remember` saves every result in a dictionary. One argument is enough. | `if x not in memory:` | `calculating 4` only once, and `16` two times |

## Harder, optional

4. Put `@timer` above `fib` in `slow_fib.py`. Why do you see so many lines? How can you measure only the first call?
5. Write a context manager `seed(number)`: it sets `random.seed(number)` for a block. What would you need to put the old luck back? Look at `random.getstate`.
