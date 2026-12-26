# Lesson 04: tasks

Guess first. Then run the code. The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. 50,000 images, 64 in one batch. How many full batches, and how many images are left? | `//` and `%` | `781` and `16` |
| 2. Calculate the average of 80, 90 and 100. | Brackets. | `90.0` |
| 3. Is `0.1 * 3` equal to `0.3`? Check it with `==` and with `math.isclose`. | `import math` first. | `False`, then `True` |

## Harder, optional

4. What is `-7 // 2`? Guess first. It rounds down, not towards zero.
5. Run `math.isclose(0, 0.0000001)`. The result is `False`. Read the documentation of `isclose`, and find the option that you need near zero.
