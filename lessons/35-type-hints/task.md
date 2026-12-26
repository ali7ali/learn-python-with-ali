# Lesson 35: tasks

Write your functions into a file, and check it with `uv run mypy my_file.py`. The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Add the types to `def shorten(text, limit=20):`. It returns `text[:limit]`. | The type comes before the default: `limit: int = 20`. | `Success: no issues found` |
| 2. `best_word(chances)` returns the word with the highest chance. For an empty dictionary, it returns `None`. | The keys are strings, the values are floats. The result is a string or nothing. | `mat`, and `None` for `{}` |
| 3. `shout(word)` returns the word in large letters. If the word is `None`, it returns a question mark. | First check `if word is None:`. After that, mypy knows that it is a string. | `MAT` and `?` |

## Harder, optional

4. Copy `messy.txt` into a file `messy.py`. Run `uv run ruff check messy.py`, then with `--fix`, then `uv run ruff format messy.py`. What is left for you?
5. Take your functions from the first parts of this course, and add type hints. Does mypy find a real bug?
