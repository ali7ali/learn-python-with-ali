# Lesson 16: tasks

Guess first. Then run the code. The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Build a phone book with two names, and add a third one. Look up a name that is not in there, without an error. | `phones.get("Ali", "unknown")` | `unknown` |
| 2. Count how often each letter is in `banana`. | `counts[letter] = counts.get(letter, 0) + 1` | `{'b': 1, 'a': 3, 'n': 2}` |
| 3. `losses = {"sgd": 0.42, "adam": 0.31, "none": 0.55}`. Find the name with the smallest loss. | Start with `best = None`, and loop over `items()`. | `adam 0.31` |

Task 2 is a famous pattern. You need it again in lesson 17.

## Harder, optional

4. You have standard settings, and the user changes some of them. Put both together: `standard | user`. Which value wins when a key is in both? Try the other order, too.
