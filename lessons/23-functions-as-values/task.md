# Lesson 23: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Sort `["attention", "is", "all", "you", "need"]` by length. | `key=` needs a function that you know well. | `['is', 'all', 'you', 'need', 'attention']` |
| 2. `chances = {"mat": 0.61, "dog": 0.08, "moon": 0.31}`. Which word has the highest chance? | `chances.get` as the key. | `mat` |
| 3. `run_all(text, functions)` sends a text through every function. | A loop: `text = function(text)`. | `hello world` for `"  Hello World.  "` |

## Harder, optional

4. Change `losses.py`: write a third loss. An error up to 1 costs nothing, and above that, it costs its size. Who wins now?
5. Sort your models by the loss, but the largest loss first. Find two ways.
