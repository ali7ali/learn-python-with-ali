# Lesson 37: tasks

Build one tool in three steps. Make a file `words.py`. Test it with `story.txt` from this folder. The answer to all three is in `answers.py`: `uv run answers.py story.txt --top 2 --lower`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. It counts the words of a file, and shows the most common ones. `--top` says how many. | `Counter(words).most_common(options.top)` | For `story.txt --top 2`: `sat 2` and `the 2` |
| 2. `--lower` makes all letters small first. | `action="store_true"` | `the 3` and `sat 2` |
| 3. If the file does not exist, log a clear error. | `options.file.exists()` and `log.error` | `ERROR no such file: nothing.txt` |

## Harder, optional

4. Add an option `--config`, so that `top` can also come from a TOML file. Which value should win?
5. Write a small program that starts `train.py` with three different learning rates, one after the other. Look at `subprocess.run`.
