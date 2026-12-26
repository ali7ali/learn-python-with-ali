# Lesson 22: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. `make_greeter(word)` gives back a function that greets. | The inner function gets the name. | `Hello, Sara!` and `Salam, Omar!` |
| 2. `make_counter(start)` counts up from the start value. | `nonlocal count` | `101 102` for the start value 100 |
| 3. `make_average()` gives back a function. Each call adds a value, and gives the average so far. | Keep a list in the outer function. | `4.0 6.0 6.0` for 4, 8, 6 |

## Harder, optional

4. Repair `problem.py` in two ways: with `global`, and with values in and out. Which one do you prefer?
5. Change `schedule.py`: after the warmup, the factor goes slowly down to 0. The function needs a second number, the total number of steps.
