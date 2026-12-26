# Lesson 65: tasks

The answers are in `answers.py`. `open_cafe()` in `cafe.py` gives you a fresh database.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Find all the orders from Dubai with coffee. | `WHERE ... AND ...` | Orders 3 and 6 |
| 2. Which drink did nobody order? | `FROM drinks LEFT JOIN orders ON ... WHERE orders.id IS NULL` | `water` |
| 3. Write `cups_in(city, at_least)`: the sum of the cups in one city, but only orders with at least so many cups. | Two question marks, and a tuple with two values. | `cups_in("Dubai", 2)` gives `9` |

## Harder, optional

4. Do task 2 with pandas, and `indicator=True`.
5. Make a database for your books or films, with two tables. Which column brings them together?
