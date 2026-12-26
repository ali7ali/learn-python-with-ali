# Lesson 52: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Ask the servers a, b and c at the same time. `sleep(0.2)` plays the waiting. Each one answers with a capital letter. | Waiting: use threads. | `['A', 'B', 'C']` |
| 2. Add all the squares up to one million, in four parts, with four processes. | Make four pairs `(start, stop)`. Don't forget `if __name__ == "__main__":`. | `True`, when you compare it with the simple sum |
| 3. A class `Counter` with the method `add()`. Eight threads call it 1,000 times. | Make a `Lock` in `__init__`, and use `with self.lock:`. | `1000` |

## Harder, optional

4. Change `max_workers` in `waiting.py` to 1, 2, 4 and 16. Explain the times.
5. Run `calculating.py` with the free-threaded Python: `uv run --python 3.14t calculating.py`.
