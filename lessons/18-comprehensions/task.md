# Lesson 18: tasks

Each answer is one line. If that is too hard, write the normal loop first, and then make it shorter. The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. The squares of the numbers 1 to 5. | `number**2` goes in, `range(1, 6)` is where it comes from. | `[1, 4, 9, 16, 25]` |
| 2. `files = ["train.py", "data.csv", "model.py", "notes.md"]`. Keep only the Python files. | `file.endswith(".py")` as a filter. | `['train.py', 'model.py']` |
| 3. `vocab = {"the": 0, "cat": 1, "sat": 2}`. Turn it around. | Loop over `vocab.items()`. | `{0: 'the', 1: 'cat', 2: 'sat'}` |

## Harder, optional

4. `counts = [2, 3, 5]`. Divide each count by the total, so that all of them together are 1. You need this in the next project.
5. Change `tokenizer.py`: take your own text, and encode your own name. What happens with a letter that is not in the text?
