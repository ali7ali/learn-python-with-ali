# Lesson 47: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Sort `[("small", 0.71), ("large", 0.93), ("medium", 0.85)]` by the score, best first. | The key is a function that takes one tuple and returns its second value. Use a lambda, and `reverse=True`. | `[('large', 0.93), ('medium', 0.85), ('small', 0.71)]` |
| 2. `count_smaller(numbers, x)`: how many numbers in a sorted list are smaller than x? | What does `bisect_left` tell you? | `3` for `[3, 8, 12, 17, 25]` and 13 |
| 3. Versions 1 to 1000. From one version on, all of them are bad. Find the first bad one with few questions. | If the middle one is bad, it could be the first bad one. So `high = middle`, and not `middle - 1`. | `700` |

## Harder, optional

4. Count how often task 3 calls `is_bad`. Is it close to log2 of 1000?
5. Sort words by length, and words with the same length by the alphabet. A key can return a tuple.
