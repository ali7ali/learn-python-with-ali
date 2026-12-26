# Lesson 08: tasks

Guess first. Then run the code. The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Count down from 5 to 1, and then print `Start!` | The step can be negative. Is the stop included? | `5 4 3 2 1 Start!`, one per line |
| 2. How often is the letter `e` in `"the model reads the text"`? | Start with `count = 0` before the loop. | `5` |
| 3. `answers = "10110"` and `guesses = "10010"`. Print the position of every wrong guess. | `for position, (answer, guess) in enumerate(zip(answers, guesses)):` The brackets are needed. | `2` |

## Harder, optional

4. Add all even numbers from 2 to 100. Use the step of `range`, and no `if`.
5. Change `epochs.py`: 3 epochs, 250 images, 64 in one batch. How many batches does one epoch have? Guess first.
