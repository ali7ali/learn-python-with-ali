# Lesson 38: tasks

You can use any assistant. If you don't want to use one, write the function yourself. The tasks are the same. The answers are in `answers.py`: `uv run pytest answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Write four tests for `split_sentences(text)`. It cuts a text into sentences. Don't write the function yet. | A normal text, an empty one, a text without an end, and spaces at the end. | Your tests fail, because there is no function |
| 2. Ask an assistant for the function. Read it, and run your tests. | Give it one example with input and output. | `4 passed`, maybe not in the first round |
| 3. Find a text that the function gets wrong, and write it down as a test. | Numbers like 3.14, names like Dr. Lee, three dots. | `['Pi is 3.', '14.']` in our version |

## Harder, optional

4. Look at `example`. Copy `windows_fixed.py` over `windows.py`, and run the tests again.
5. Ask the assistant for tests, after you wrote yours. Which edge cases did you forget? Which of its tests are wrong?
