# Lesson 74: tasks

The answers are in `answers.py`. Run `example.py` first.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Show only the runs with one status. | A list comprehension over `store.runs()` | `['broken']` for "failed" |
| 2. Which settings are different in two runs? | Put the keys of both together with <code>&#124;</code>, and compare the values. | `{'rate': (0.01, 0.1)}` |
| 3. Write all results of one run into a CSV file. | `csv.writer`, and `newline=""` | `40 rows` |

## Harder, optional

4. Make each task a new command: `runlog list --status failed`, `runlog diff 1 2`, `runlog export 3`. Write a test for each one first.
5. Track the 30 penguin runs of lesson 70 with runlog.
