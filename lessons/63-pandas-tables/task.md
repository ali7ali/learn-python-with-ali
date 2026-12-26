# Lesson 63: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Find all the coffee orders that have stars. | Two masks with `&`, and `orders["stars"].notna()`. | Orders 2 and 6 |
| 2. Which day of the week was each order? How many orders came on each day? | `orders["day"].dt.day_name()`, then `value_counts()`. | Thursday and Friday have 2 |
| 3. Clean the cities, save the table, and load it again. | `orders.to_csv("clean.csv", index=False)` | The new table has 8 rows |

## Harder, optional

4. Save the table without `index=False`, and load it again. What is different?
5. Find a CSV file about your city or your sport. Write down five problems in the data.
