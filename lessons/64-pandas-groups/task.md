# Lesson 64: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. How many cups did we sell on each day? | `orders.groupby("day")` | 3, 4, 6, 2 and 1 |
| 2. Which drink brings the most money? | Join first. Then group by the drink, and `sort_values(ascending=False)`. | coffee `24.5`, juice `12.0`, tea `12.0` |
| 3. Which part of the cups of its city is each order, in percent? | `groupby("city")["cups"].transform("sum")` has the same length as the table. | `22.0`, `20.0`, `33.0`, … |

## Harder, optional

4. Do task 2 with Polars.
5. Add a second price for tea to `drinks`, and join again, first without `validate` and then with it.
