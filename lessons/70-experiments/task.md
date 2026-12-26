# Lesson 70: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Run 5 neighbors with 20 seeds, with and without scaling. How often is scaling better? | `replace(base, seed=seed, scale=True)`, then `(scaled > plain).sum()` | `0.762 0.99 20`: always |
| 2. Write `Settings(neighbours=3)`, with a u. What happens, and why is that good? | `try` and `except TypeError` | `Settings.__init__() got an unexpected keyword argument` |
| 3. Save the version of your code, too. | `git rev-parse --short HEAD` with `subprocess.run`, from lesson 36 | A short name of the commit, or `no commit` |

## Harder, optional

4. Change one number in a copy of the CSV file. How does the hash change?
5. Add a new setting: which columns do we use? Compare the bill alone with all four columns.
