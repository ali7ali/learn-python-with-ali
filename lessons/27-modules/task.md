# Lesson 27: tasks

Work in this folder, next to `textkit`. The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. `same_text(first, second)` tells you if two texts are the same after cleaning. | `from textkit.clean import clean`, then compare the two results. | `True` for `"The end."` and `"the end"` |
| 2. `days_until(day, today)` returns the days between two dates. | Subtract the dates, and take `.days`. For the real today: `date.today()`. | `29` from 1 June to 30 June 2027 |
| 3. `pick(items, count, seed=0)` returns some random items, but always the same ones. | `random.Random(seed)` makes its own source of luck. It has a function `sample`. | `True`, if you compare two calls with `==` |

## Harder, optional

4. Add a third module `textkit/digits.py` with a function that counts the digits in a text. Use it in `main.py`.
5. Start `python -m this`. What does the `-m` do? Then try `python -m calendar 2027`.
