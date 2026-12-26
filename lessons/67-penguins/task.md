# Lesson 67: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. What is the mean weight, for each species and sex? | `groupby(["species", "sex"])`, and `unstack()` for a wide table. | Male Gentoo penguins are the heaviest: `5485.0` grams |
| 2. Do longer flippers mean more weight? First for all, then inside each species. | `.corr()`. Is it the same trick as with the bills? | `0.87` for all, and `0.47`, `0.64`, `0.7` in the groups. This time, the direction stays the same |
| 3. Which species lives on which island? | `pd.crosstab(raw["species"], raw["island"])` | Only the Adelie lives on all three islands |

## Harder, optional

4. Can you find a better rule with the flipper? Test it with the same test part, but only once.
5. Take another free dataset, and write a notebook with one question, two charts, and one honest answer.
