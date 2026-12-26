# Lesson 15: tasks

Guess first. Then run the code. The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. `date = (2027, 1, 15)`. Unpack it, and print it as day, month, year. | Three values need three names. Then an f-string. | `15.1.2027` |
| 2. `["<start>", "I", "like", "cats"]`. Take the first token, and then all the others. | A name with a star takes the rest. | `<start>` and `['I', 'like', 'cats']` |
| 3. How many minutes and seconds are 500 seconds? | `divmod(500, 60)` | `8 20` |

## Harder, optional

4. The Fibonacci numbers start with 0 and 1. Every new number is the sum of the last two. Print all of them that are smaller than 50. One line does the main work: `a, b = b, a + b`.
