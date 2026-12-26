# Lesson 32: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. `hashtags(text)` returns all words with a hash sign in front. | The hash sign, then one or more `\w`. | `['#python', '#ai']` |
| 2. `hide_numbers(text)` replaces every number with 6 or more digits. | `\d{6,}` means 6 or more. A plus sign in front is possible: `\+?` | `Call <PHONE> or room 12` |
| 3. `read_log(line)` returns the step and the loss, or `None`. | `re.search` with two groups. Turn them into `int` and `float`. | `(300, 1.25)` and `None` |

## Harder, optional

4. Real phone numbers have spaces: `+971 50 000 0000`. Change your pattern. Which wrong things does it find now?
5. Read a line from an error message: `File "train.py", line 42, in main`. Take out the file, the number and the function.
