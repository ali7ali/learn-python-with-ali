# Lesson 53: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Tea takes 0.2 seconds, and toast 0.1. Make both at the same time. | A `TaskGroup` with two tasks. | `toast is ready`, then `tea is ready` |
| 2. `ask_again(function, times=3)`: if there is a `ConnectionError`, wait a little and ask again. After the last try, let the error through. | `try` and `except` in a `for` loop. `raise` alone gives the same error again. | `here I am`, at the third try |
| 3. Six jobs in a queue, and two workers. | Start two tasks with the same worker function. Wait with `queue.join()`, and then cancel both. | All six jobs are done, and both workers have helped |

## Harder, optional

4. In `server.py`, let the users come at different times, with `await asyncio.sleep(...)`. How do the batches change?
5. Add a time limit to `user` in `server.py`. What should happen to a user who doesn't want to wait anymore?
