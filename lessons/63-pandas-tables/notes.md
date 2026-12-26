## 1. The question

Eight orders of a small cafe, typed by hand: `Dubai`, `dubai `, `Tea`, `tea`, and some holes. How much money did we earn? First, we have to clean up.

## 2. The six steps

| Step | What we learn |
| --- | --- |
| 1. Load | Read a file, and look at it |
| 2. Select | Rows and columns |
| 3. Filter | Only what you need |
| 4. Text | Clean the words |
| 5. Missing | Find the holes |
| 6. Change | New columns, and safe changes |

## 3. Load, select and filter

```python
import pandas as pd

orders = pd.read_csv("data/orders.csv", parse_dates=["day"])
orders.head(3)
orders.shape  # (8, 6)
orders.info()
```

| Code | What you get |
| --- | --- |
| `orders["cups"]` | One column, a Series |
| `orders[["drink", "cups"]]` | A smaller table |
| `orders.loc[0, "drink"]` | One place, by name |
| `orders.iloc[-1]` | The last row, by position |
| `orders[orders["cups"] > 2]` | Only some rows |
| `orders["drink"].value_counts()` | How often is each value there? |

## 4. Clean text

```python
orders["city"] = orders["city"].str.strip().str.title()
orders["drink"] = orders["drink"].str.lower()
```

In pandas 3, a text column has the type `str`. In older versions, it was `object`.

## 5. Missing values

| Code | What it does |
| --- | --- |
| `orders.isna().sum()` | Counts the holes in every column |
| `orders["stars"].mean()` | Leaves the holes out: 23 / 6 |
| `orders["city"].fillna("unknown")` | Fills the holes |
| `orders.dropna(subset=["stars"])` | Leaves out rows without stars |

Never write a zero only to make the hole go away. "No stars" and "zero stars" are not the same.

## 6. Change a table safely

```python
orders["price"] = orders["drink"].map(price)
orders["total"] = orders["cups"] * orders["price"]
orders.loc[orders["cups"] >= 3, "total"] *= 0.9
```

`table["cups"][0] = 100` changes nothing in pandas 3, and shows a `ChainedAssignmentError` warning. Always use one step: `table.loc[0, "cups"] = 100`.

**In AI:** ask four questions before every training. Are there holes? Is something there twice? How long are the texts? Are there enough examples of each label?

## 7. Common mistakes

| Mistake | Better |
| --- | --- |
| `t["cups"][0] = 5` | `t.loc[0, "cups"] = 5` |
| `t.dropna()`, and the result is lost | `t = t.dropna()` |
| A loop over the rows | `t["cups"] * t["price"]` |
| `t.fillna(0)` for everything | First ask why it's missing |

## 8. Your turn

1. Find all the coffee orders with stars.
2. Which day of the week was it?
3. Clean, save, and load again.

## 9. Check yourself

1. What is the difference between `t["a"]` and `t[["a"]]`?
2. You filter a table. Why do the rows have the numbers 2 and 4?
3. You take a part of a table and change it. Does the original change in pandas 3?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. A Series, and a table with one column. 2. They keep their old index. 3. No.

## Read more

- [10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html)
- [Copy-on-Write](https://pandas.pydata.org/docs/user_guide/migration.html)
