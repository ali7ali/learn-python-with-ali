## 1. The question

A table has a hundred million rows. You don't want to load it. You want to send a question, and get only the answer.

## 2. The six steps

| Step | What we learn |
| --- | --- |
| 1. SELECT | Which columns? |
| 2. WHERE | Which rows? |
| 3. GROUP BY | One answer for each group |
| 4. JOIN | Two tables |
| 5. Python | Ask safely, with `?` |
| 6. Write | All or nothing |

## 3. SQL and pandas

| SQL | pandas |
| --- | --- |
| `SELECT drink, cups` | `t[["drink", "cups"]]` |
| `LIMIT 3` | `t.head(3)` |
| `WHERE cups >= 2` | `t[t["cups"] >= 2]` |
| `ORDER BY cups DESC` | `t.sort_values("cups", ascending=False)` |
| `GROUP BY city` | `t.groupby("city")` |
| `JOIN ... ON` | `t.merge(..., on=...)` |

`WHERE` filters rows before the groups are made. `HAVING` filters the groups after.

```sql
SELECT o.city, SUM(o.cups * d.price) AS total
FROM orders AS o
JOIN drinks AS d ON d.drink = o.drink
GROUP BY o.city
ORDER BY total DESC
```

## 4. From Python

```python
import sqlite3

db = sqlite3.connect("cafe.db")
for row in db.execute("SELECT id, drink FROM orders WHERE city = ?", (city,)):
    print(row)
db.close()
```

**Never** build a question with an f-string. Somebody can type `x' OR '1' = '1`, and your program shows all the orders. This attack is called SQL injection. With `?`, the value stays a value.

## 5. Write: all or nothing

```python
with db:
    db.execute("UPDATE drinks SET price = 0")
    db.execute("INSERT INTO orders VALUES (9, ...)")  # an error here
```

If there is an error in the block, everything goes back. This is called a transaction. The `with` doesn't close the database.

## 6. In AI: do people like your model?

```sql
SELECT model, COUNT(*), AVG(tokens), AVG(liked)
FROM chats
GROUP BY model
```

`liked` is 1 or 0, so the mean is the part of the people who are happy. With `pd.read_sql(question, db)`, the answer becomes a pandas table.

## 7. Common mistakes

| Mistake | Better |
| --- | --- |
| An f-string in SQL | `?`, and the values in a tuple |
| `(city)` | `(city,)`, a tuple needs the comma |
| `INSERT` without `with db:` or `commit()` | `with db:` |
| `UPDATE` without `WHERE` | It changes every row! |

## 8. Your turn

1. Find the orders from Dubai with coffee.
2. Which drink did nobody order?
3. Write a safe function with two values from outside.

## 9. Check yourself

1. What is the difference between `WHERE` and `HAVING`?
2. Why is the f-string dangerous?
3. Two changes belong together, and the second one fails. What happens inside `with db:`?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. `WHERE` filters rows, `HAVING` filters groups. 2. The value can become a part of the SQL. 3. The first change is taken back, too.

## Read more

- [sqlite3 in Python](https://docs.python.org/3/library/sqlite3.html)
- [SQL as understood by SQLite](https://www.sqlite.org/lang.html)
