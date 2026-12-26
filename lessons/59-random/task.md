# Lesson 59: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Two dice: how likely is the sum 7? Compare it with the formula, 6 of 36. | `rng.integers(1, 7, size=(1_000_000, 2))`, then `sum(axis=1)`. | `0.167 0.167` |
| 2. Split ten examples: eight for training, two for the test. Nothing may be in both. | `rng.permutation(10)`, then two slices. | `8 2 []` |
| 3. Find pi. Throw points into a square, and count the ones inside a quarter of a circle. | `(points**2).sum(axis=1) < 1`, then times 4. | About `3.14` |

## Harder, optional

4. How many people do you need, so that the same birthday has a chance of 90 %?
5. Three doors, one car: the Monty Hall game. Play it 100,000 times. Is it better to change the door?
