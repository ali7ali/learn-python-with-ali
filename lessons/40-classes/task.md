# Lesson 40: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. A class `Average` with the methods `add(value)` and `mean()`. | Keep a `total` and a `count` in `self`. What should `mean()` return before the first value? | `None`, then `0.7` for 0.9 and 0.5 |
| 2. A class `Vocabulary` with `add(word)`. It returns the number of the word. | A dictionary in `self`. The next free number is the length of the dictionary. | `[0, 1, 0, 2]` for the, cat, the, dog |
| 3. A class `Robot` that counts how many robots were made. | `count = 0` in the class, and `Robot.count += 1` in `__init__`. | `2` |

## Harder, optional

4. Give `Vocabulary` a second method: from the number back to the word.
5. Let `LineModel` save the loss of each round in a list. Does it get smaller every time?
