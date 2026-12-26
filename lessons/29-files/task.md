# Lesson 29: tasks

The files for these tasks are in the folder `data`. The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. `count_file(path)` returns the number of lines, words and characters. Go line by line. | Three counters, and `line.split()` for the words. | `(10, 68, 355)` for `story.txt` |
| 2. `best_loss(path)` returns the smallest loss of `log.txt`. | The loss is the last word: `line.split()[-1]`. Then `float` and `min`. | `0.3` |
| 3. `largest(folder, count=3)` returns the names of the largest files. | `folder.rglob("*")`, `path.is_file()`, and sort by `path.stat().st_size`. | `['story.txt', 'log.txt']` |

## Harder, optional

4. Write a program that adds the time and one line of text to a diary file. Every start adds a new line.
5. Change `split.py`: mix the lines first, with a seed. Why can this be better for the test? When would it be a bad idea?
