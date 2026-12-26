# Lesson 21: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. `make_prompt(question, language, words)`. The last two have default values: `"English"` and `50`. | Use an f-string. | `What is a list? Answer in English, with at most 20 words.` |
| 2. `spread(...)` takes any number of values, and gives back the largest minus the smallest. | One star. Then `max` and `min`. | `spread(3, 9, 4)` gives `6` |
| 3. Repair `def add_word(word, words=[]):`. It should start a new list for each call. | `None` as the default value. | `['cat'] ['dog']` |

## Harder, optional

4. Look at `help(sorted)` and `help(print)`. Which arguments have a default value? Which ones need a name?
5. Change `experiments.py`: try every learning rate with two batch sizes. How many experiments do you get?
