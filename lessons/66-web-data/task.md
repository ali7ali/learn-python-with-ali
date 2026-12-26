# Lesson 66: tasks

The answers are in `answers.py`. Start the practice server with `server = start()` from `practice_server.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Get the titles of all the books on page 2. | `params={"page": 2}` | `Book 11`, `Book 12`, … |
| 2. Write a generator `all_books()` that gives one book after the other, over all the pages. | A `while` loop with `yield from`. | 25 books |
| 3. Write `fetch_once(url)`. It remembers the answer, and never asks for the same address twice. | A dictionary `saved = {}`. | Two calls, but only one question to the server |

## Harder, optional

4. Run `pypi.py`, and change it: which version of your favorite package is the newest?
5. Save the answers of task 3 in a JSON file, so that they are still there tomorrow.
