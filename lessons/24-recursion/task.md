# Lesson 24: tasks

Always start with the base case. The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. `factorial(n)`: 5 * 4 * 3 * 2 * 1 | The factorial of 0 is 1. | `120` for 5 |
| 2. `depth(value)`: how deep is a nested list? A number has the depth 0. | 1 plus the largest depth of all parts. For an empty list: `max(..., default=0)`. | `0 1 3` for `7`, `[1, 2]` and `[1, [2, [3]]]` |
| 3. `files(tree)`: all file names in a tree of folders. A file has the value `None`. | Like `flatten`, but with `tree.items()`. | `['model.py', 'load.py', 'README.md']` |

The folders for task 3:

```python
folders = {"src": {"model.py": None, "data": {"load.py": None}}, "README.md": None}
```

## Harder, optional

4. Change `graph.py`: add minus and division. Which formula gives 2.5?
5. Write `count` without recursion: keep a list of parts that you still have to look at, and use `pop` in a while loop.
